from email.message import Message
from io import BytesIO
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError
from course_project.openai_client import OpenAIClient, load_key, spent, reservation, cost, append_event
from course_project.pipeline import ABSTENTION, hosted_run, run_pair


def response(text='answer', *, finish_reason='stop', usage=None):
    return 200, 'request-fixture', json.dumps({
        'choices': [{'finish_reason': finish_reason, 'message': {'content': text}}],
        'usage': usage, 'model': 'model-fixture', 'id': 'response-fixture',
    }).encode(), None


class ClientTests(unittest.TestCase):
    def test_key_loading_without_evaluation(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / '.env'
            path.write_text('# ignored\nOTHER=x\nOPENAI_API_KEY="fake-test-only"\n')
            self.assertEqual(load_key(path), 'fake-test-only')
            path.write_text('OPENAI_API_KEY=a\nOPENAI_API_KEY=b\n')
            with self.assertRaises(ValueError):
                load_key(path)

    def test_payload_usage_and_cumulative_budget(self):
        with tempfile.TemporaryDirectory() as directory:
            ledger = Path(directory) / 'spending.jsonl'
            calls = []

            def transport(payload):
                calls.append(payload)
                return response(usage={'prompt_tokens': 100, 'completion_tokens': 20})

            client = OpenAIClient('fake', ledger, transport)
            result = client('hello')
            self.assertAlmostEqual(spent(ledger), cost(100, 20))
            self.assertEqual(result['input_tokens'], 100)
            self.assertGreaterEqual(result['api_latency_seconds'], 0)
            self.assertEqual(calls[0]['model'], 'gpt-4.1-mini')
            self.assertEqual(calls[0]['temperature'], 0)
            self.assertEqual(calls[0]['max_completion_tokens'], 600)
            append_event(ledger, {'usd_delta': 2})
            blocked = client('blocked')
            self.assertEqual(blocked['error'], 'BudgetExceeded')
            self.assertEqual(blocked['error_phase'], 'budget')
            self.assertIs(blocked['attempted'], False)
            self.assertIsNone(blocked['api_latency_seconds'])
            self.assertEqual(len(calls), 1)

    def test_unknown_usage_and_errors_retain_reservation_no_retry(self):
        with tempfile.TemporaryDirectory() as directory:
            ledger = Path(directory) / 'spending.jsonl'
            calls = []

            def fail(payload):
                calls.append(payload)
                raise TimeoutError('provider error text')

            failed = OpenAIClient('fake', ledger, fail)('hello')
            self.assertIs(failed['attempted'], True)
            self.assertEqual(failed['error'], 'TimeoutError')
            self.assertEqual(failed['error_phase'], 'transport')
            self.assertGreaterEqual(failed['api_latency_seconds'], 0)
            self.assertIsNone(failed['input_tokens'])
            self.assertNotIn('provider error text', json.dumps(failed))
            self.assertEqual(len(calls), 1)
            self.assertAlmostEqual(spent(ledger), reservation('hello'))
            result = OpenAIClient('fake', ledger, lambda _: response(usage={
                'prompt_tokens': 10, 'completion_tokens': True, 'total_tokens': 20,
            }))('hello')
            self.assertEqual(result['input_tokens'], 10)
            self.assertIsNone(result['output_tokens'])
            self.assertEqual(result['provider_total_tokens'], 20)
            self.assertIsNone(result['estimated_cost_usd'])
            self.assertAlmostEqual(spent(ledger), 2 * reservation('hello'))

    def test_response_failures_keep_metadata_and_usage_in_pair(self):
        question = {'question_id': 'test', 'question': 'Cash?', 'document_id': 'AMD_2022_10K'}
        with tempfile.TemporaryDirectory() as directory:
            ledger = Path(directory) / 'spending.jsonl'
            usage = {'prompt_tokens': 12, 'completion_tokens': 9, 'total_tokens': 21}
            cases = [
                (response('partial', finish_reason='length', usage=usage), 'IncompleteModelResponse', 'response', 21),
                (response(None, usage=usage), 'EmptyModelResponse', 'response', 21),
                ((200, 'request-fixture', b'invalid JSON', None), 'JSONDecodeError', 'response', None),
                ((200, 'request-fixture', json.dumps({'usage': usage, 'choices': []}).encode(), None),
                 'IndexError', 'response', 21),
                (response('not verifier JSON', usage=usage), 'JSONDecodeError', 'verification_output', 21),
            ]
            for failure, error, phase, tokens in cases:
                with self.subTest(error=error, phase=phase):
                    replies = iter([response(usage=usage), failure])
                    pair = run_pair(question, [], 0, OpenAIClient('fake', ledger, lambda _: next(replies)))
                    stage = pair['verification']
                    self.assertIs(stage['attempted'], True)
                    self.assertEqual(stage['error'], error)
                    self.assertEqual(stage['error_phase'], phase)
                    self.assertEqual(stage['http_status'], 200)
                    self.assertEqual(stage['provider_request_id'], 'request-fixture')
                    self.assertGreaterEqual(stage['api_latency_seconds'], 0)
                    self.assertEqual(stage['provider_total_tokens'], tokens)
                    self.assertEqual(stage['input_tokens'], usage['prompt_tokens'] if tokens is not None else None)
                    self.assertEqual(pair['verified_workflow_tokens'], 21 + tokens if tokens is not None else None)
                    self.assertNotIn('decision', pair)
                    if error == 'IncompleteModelResponse':
                        self.assertEqual(stage['text'], 'partial')
                        self.assertEqual(stage['finish_reason'], 'length')

    def test_http_error_through_real_adapter_keeps_status_and_omits_error_body(self):
        headers = Message()
        headers['X-Request-ID'] = 'request-http-error'
        body = BytesIO(b'{"error":"sensitive provider message","usage":{"prompt_tokens":4}}')
        with tempfile.TemporaryDirectory() as directory, patch('urllib.request.build_opener') as opener:
            opener.return_value.open.side_effect = HTTPError(
                'https://api.openai.com/v1/chat/completions', 429, 'sensitive reason', headers, body,
            )
            stage = OpenAIClient('fake', Path(directory) / 'spending.jsonl')('hello')
            self.assertEqual(stage['error'], 'HTTPError')
            self.assertEqual(stage['error_phase'], 'transport')
            self.assertEqual(stage['http_status'], 429)
            self.assertEqual(stage['provider_request_id'], 'request-http-error')
            self.assertEqual(stage['input_tokens'], 4)
            self.assertIsNone(stage['output_tokens'])
            self.assertNotIn('sensitive', json.dumps(stage))
            request = opener.return_value.open.call_args.args[0]
            self.assertEqual(request.get_method(), 'POST')
            self.assertEqual(opener.return_value.open.call_args.kwargs['timeout'], 60)
            opener.return_value.open.assert_called_once()

    def test_response_read_timeout_keeps_available_http_metadata(self):
        http_response = MagicMock()
        http_response.status = 200
        http_response.headers = {'x-request-id': 'request-read-timeout'}
        http_response.read.side_effect = TimeoutError('partial response')
        with tempfile.TemporaryDirectory() as directory, patch('urllib.request.build_opener') as opener:
            opener.return_value.open.return_value = http_response
            stage = OpenAIClient('fake', Path(directory) / 'spending.jsonl')('hello')
        self.assertIs(stage['attempted'], True)
        self.assertEqual(stage['error'], 'TimeoutError')
        self.assertEqual(stage['error_phase'], 'transport')
        self.assertEqual(stage['http_status'], 200)
        self.assertEqual(stage['provider_request_id'], 'request-read-timeout')
        self.assertGreaterEqual(stage['api_latency_seconds'], 0)
        self.assertIsNone(stage['input_tokens'])

    def test_hosted_runner_with_fake_transport_only(self):
        from course_project.pipeline import QUESTION_IDS
        with tempfile.TemporaryDirectory() as directory:
            here = Path(directory)
            (here / 'results').mkdir()
            (here / '.env').write_text('OPENAI_API_KEY=fake-test-only')
            rows = [{'question': {'question_id': qid, 'question': 'cash', 'document_id': 'AMD_2022_10K'},
                     'evidence': [{'passage_id': f'{qid}-second'}, {'passage_id': f'{qid}-first'}],
                     'retrieval_seconds': 0.01} for qid in QUESTION_IDS]
            calls = []
            draft = '  Cash was €9 million.\n'

            def read_records():
                return [json.loads(line) for line in
                        next((here / 'results').glob('experiment-*.jsonl')).read_text().splitlines()]

            def transport(_self, payload):
                question_number, verification = divmod(len(calls), 2)
                row = rows[question_number]
                request_body = json.loads(payload['messages'][0]['content'].split('\n', 1)[1])
                last_events = read_records()
                current_attempt = last_events[-1]
                self.assertEqual(current_attempt['event'], 'request_started')
                self.assertEqual(current_attempt['question_id'], row['question']['question_id'])
                self.assertEqual(current_attempt['stage'], 'verification' if verification else 'baseline')
                self.assertEqual(request_body['evidence'], row['evidence'])
                calls.append(payload)
                if not verification:
                    text = draft
                    self.assertNotIn('baseline_answer', request_body)
                else:
                    checkpoint = last_events[-2]
                    self.assertEqual(checkpoint['event'], 'baseline_saved')
                    self.assertEqual(checkpoint['baseline']['text'], request_body['baseline_answer'])
                    self.assertEqual(checkpoint['evidence'], request_body['evidence'])
                    decisions = [
                        {'decision': 'ACCEPT', 'final_answer': draft},
                        {'decision': 'REVISE', 'final_answer': 'Cash was €8 million.',
                         'evidence_refs': [row['evidence'][0]['passage_id']]},
                        {'decision': 'ABSTAIN', 'final_answer': ABSTENTION},
                    ]
                    text = json.dumps(decisions[question_number])
                return response(text, usage={'prompt_tokens': 100, 'completion_tokens': 20})

            with (patch('course_project.pipeline.HERE', here),
                  patch('course_project.pipeline.dry_run', return_value=(rows, 0.1, 'fixture.json')),
                  patch.object(OpenAIClient, '_request', transport)):
                hosted_run(True)
            self.assertEqual(len(calls), 6)
            records = read_records()
            self.assertEqual(len(records), 13)  # header plus two starts, a baseline checkpoint and a result per case
            pairs = records[4::4]
            self.assertEqual([row['decision'] for row in pairs], ['ACCEPT', 'REVISE', 'ABSTAIN'])
            self.assertEqual(pairs[0]['final_answer'], draft)
            for pair in pairs:
                self.assertEqual(pair['verified_workflow_tokens'], 240)
                for stage in ('baseline', 'verification'):
                    self.assertIs(pair[stage]['attempted'], True)
                    self.assertGreaterEqual(pair[stage]['api_latency_seconds'], 0)
            self.assertAlmostEqual(spent(here / 'local/spending.jsonl'), 6 * cost(100, 20))

    def test_failed_baseline_and_budget_block_have_distinct_attempt_records(self):
        question = {'question_id': 'test', 'question': 'Cash?', 'document_id': 'AMD_2022_10K'}
        with tempfile.TemporaryDirectory() as directory:
            ledger = Path(directory) / 'spending.jsonl'
            events = []

            def timeout(_payload):
                self.assertEqual(events[-1]['event'], 'request_started')
                raise TimeoutError('fixture')

            pair = run_pair(question, [], 0, OpenAIClient('fake', ledger, timeout),
                            events.append, log_request_starts=True)
            self.assertEqual([event['event'] for event in events], ['request_started', 'baseline_failed'])
            self.assertIs(pair['baseline']['attempted'], True)
            self.assertIs(pair['verification']['attempted'], False)
            self.assertIsNone(pair['verification']['api_latency_seconds'])

            append_event(ledger, {'usd_delta': 2})
            events.clear()
            pair = run_pair(question, [], 0, OpenAIClient('fake', ledger, timeout),
                            events.append, log_request_starts=True)
            self.assertEqual([event['event'] for event in events], ['baseline_failed'])
            self.assertEqual(pair['baseline']['error'], 'BudgetExceeded')
            self.assertIs(pair['baseline']['attempted'], False)

    def test_paid_execution_gate(self):
        with patch('course_project.pipeline.dry_run') as dry:
            with self.assertRaises(ValueError):
                hosted_run(False)
            dry.assert_not_called()
