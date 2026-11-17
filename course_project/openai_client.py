"""Minimal OpenAI transport and persistent conservative spending reservations."""
import json
import os
from pathlib import Path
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
        with urllib.request.build_opener(NoRedirect).open(request, timeout=60) as response:
            return json.load(response)

    def __call__(self, text):
        reserved = reservation(text)
        if spent(self.ledger) + reserved > LIMIT:
            raise RuntimeError('Experiment budget exhausted')
        # Durable reservation BEFORE sending; failures/interruptions retain it.
        append_event(self.ledger, {'event': 'reserve', 'usd_delta': reserved})
        payload = {'model': MODEL, **GENERATION, 'messages': [{'role': 'user', 'content': text}]}
        start = perf_counter()
        response = self.transport(payload)
        api_latency = perf_counter() - start
        usage = response.get('usage') or {}
        it, ot = usage.get('prompt_tokens'), usage.get('completion_tokens')
        valid = all(type(v) is int and v >= 0 for v in (it, ot))
        actual = cost(it, ot) if valid else None
        if actual is not None:
            append_event(self.ledger, {'event': 'settle', 'usd_delta': actual - reserved,
                                      'input_tokens': it, 'output_tokens': ot})
        choice = response['choices'][0]
        if choice.get('finish_reason') != 'stop':
            raise ValueError('Incomplete model response')
        return {'text': choice['message']['content'], 'input_tokens': it if valid else None,
                'output_tokens': ot if valid else None, 'estimated_cost_usd': actual,
                'reserved_cost_usd': reserved, 'api_latency_seconds': api_latency, 'model': response.get('model', MODEL),
                'response_id': response.get('id')}
