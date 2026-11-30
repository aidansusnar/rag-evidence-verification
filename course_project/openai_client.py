"""Minimal OpenAI transport and persistent conservative spending reservations."""
from http.client import HTTPException
import json
import os
from pathlib import Path
from urllib.error import HTTPError
import urllib.request
from time import perf_counter

MODEL = 'gpt-4.1-mini'
GENERATION = {'temperature': 0, 'max_completion_tokens': 600}
PRICING = {'input_per_million': 0.40, 'output_per_million': 1.60,
           'checked_date': '2026-11-17',
           'source': 'https://developers.openai.com/api/docs/models/gpt-4.1-mini'}
LIMIT = 2.0


def load_key(path):
    """Read only OPENAI_API_KEY; no shell evaluation, interpolation, or logging."""
    values = []
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        name, separator, value = line.partition('=')
        if name.strip() == 'OPENAI_API_KEY' and separator:
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
                value = value[1:-1]
            values.append(value)
    if len(values) != 1 or not values[0] or any(c.isspace() for c in values[0]):
        raise ValueError('Expected exactly one nonempty OPENAI_API_KEY in course_project/.env')
    return values[0]


def cost(input_tokens, output_tokens):
    return (input_tokens * PRICING['input_per_million'] + output_tokens * PRICING['output_per_million']) / 1_000_000


def reservation(text):
    # Byte length overestimates ordinary BPE text tokens; 512 covers chat framing.
    return cost(len(text.encode('utf-8')) + 512, GENERATION['max_completion_tokens'])


def append_event(path, event):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a') as stream:
        stream.write(json.dumps(event) + '\n')
        stream.flush()
        os.fsync(stream.fileno())


def spent(path):
    if not path.exists():
        return 0.0
    events = [json.loads(line) for line in path.read_text().splitlines()]
    total = 0.0
    for event in events:
        total += event['usd_delta']
    if total < -1e-9:
        raise ValueError('Invalid spending ledger')
    return total


class OpenAIClient:
    """Caller must hold the experiment lock. No retries or automatic redirects."""
    def __init__(self, key, ledger, transport=None):
        self._key = key
        self.ledger = ledger
        self.transport = transport or self._request

    def _request(self, payload):
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, req, fp, code, msg, headers, newurl):
                return None
        request = urllib.request.Request(
            'https://api.openai.com/v1/chat/completions',
            data=json.dumps(payload).encode(),
            headers={'Authorization': 'Bearer ' + self._key, 'Content-Type': 'application/json'},
            method='POST')
        try:
            response = urllib.request.build_opener(NoRedirect).open(request, timeout=60)
        except HTTPError as exc:
            response = exc
        with response:
            status = response.status
            request_id = response.headers.get('x-request-id')
            try:
                return status, request_id, response.read(), None
            except (OSError, HTTPException) as exc:
                return status, request_id, None, type(exc).__name__

    def __call__(self, text, *, on_attempt=None):
        record = {'attempted': False, 'api_latency_seconds': None, 'http_status': None,
                  'input_tokens': None, 'output_tokens': None, 'provider_total_tokens': None,
                  'estimated_cost_usd': None, 'reserved_cost_usd': None, 'model': None,
                  'provider_request_id': None, 'response_id': None, 'finish_reason': None}
        phase = 'budget'
        try:
            reserved = reservation(text)
            if spent(self.ledger) + reserved > LIMIT:
                return {**record, 'error': 'BudgetExceeded', 'error_phase': phase}
            # Durable reservation before sending; failures and interruptions retain it.
            append_event(self.ledger, {'event': 'reserve', 'usd_delta': reserved})
            record['reserved_cost_usd'] = reserved
            payload = {'model': MODEL, **GENERATION, 'messages': [{'role': 'user', 'content': text}]}
            phase = 'checkpoint'
            if on_attempt is not None:
                on_attempt(reserved)
            phase = 'transport'
            start = perf_counter()
            record['attempted'] = True
            try:
                status, request_id, body, read_error = self.transport(payload)
            finally:
                record['api_latency_seconds'] = perf_counter() - start
            record.update(http_status=status, provider_request_id=request_id)
            if read_error is not None:
                return {**record, 'error': read_error, 'error_phase': phase}
            if not 200 <= status < 300:
                record.update(error='HTTPError', error_phase=phase)

            phase = 'response'
            response = json.loads(body)
            if not isinstance(response, dict):
                raise ValueError('Expected provider response object')
            for field, key in (('model', 'model'), ('response_id', 'id')):
                if isinstance(response.get(key), str):
                    record[field] = response[key]
            usage = response.get('usage')
            if isinstance(usage, dict):
                for field, key in (('input_tokens', 'prompt_tokens'), ('output_tokens', 'completion_tokens'),
                                   ('provider_total_tokens', 'total_tokens')):
                    count = usage.get(key)
                    if type(count) is int and count >= 0:
                        record[field] = count
            if 'error' not in record:
                choice = response['choices'][0]
                reason = choice.get('finish_reason')
                if isinstance(reason, str):
                    record['finish_reason'] = reason
                message = choice.get('message')
                if isinstance(message, dict) and isinstance(message.get('content'), str):
                    record['text'] = message['content']
                if record['finish_reason'] != 'stop':
                    record.update(error='IncompleteModelResponse', error_phase=phase)
                elif not record.get('text', '').strip():
                    record.update(error='EmptyModelResponse', error_phase=phase)
        except Exception as exc:
            if 'error' not in record:
                record.update(error=type(exc).__name__, error_phase=phase)
            # Store error types only. Provider messages may contain request data.

        it, ot = record['input_tokens'], record['output_tokens']
        if None not in (it, ot):
            actual = cost(it, ot)
            record['estimated_cost_usd'] = actual
            try:
                append_event(self.ledger, {'event': 'settle', 'usd_delta': actual - reserved,
                                          'input_tokens': it, 'output_tokens': ot})
            except OSError as exc:
                record['accounting_error'] = type(exc).__name__
                if 'error' not in record:
                    record.update(error='LedgerSettlementFailure', error_phase='budget')
        return record
