import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from course_project.openai_client import OpenAIClient, load_key, spent, reservation, cost, append_event
from course_project.pipeline import hosted_run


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
                return {'choices': [{'finish_reason': 'stop', 'message': {'content': 'answer'}}],
                        'usage': {'prompt_tokens': 100, 'completion_tokens': 20}, 'model': 'gpt-4.1-mini'}
            client = OpenAIClient('fake', ledger, transport)
            result = client('hello')
            self.assertAlmostEqual(spent(ledger), cost(100, 20))
            self.assertEqual(result['input_tokens'], 100)
            self.assertGreaterEqual(result['api_latency_seconds'], 0)
            self.assertEqual(calls[0]['model'], 'gpt-4.1-mini')
            self.assertEqual(calls[0]['temperature'], 0)
            self.assertEqual(calls[0]['max_completion_tokens'], 600)
            append_event(ledger, {'usd_delta': 2})
            with self.assertRaises(RuntimeError):
                client('blocked')
            self.assertEqual(len(calls), 1)

    def test_unknown_usage_and_errors_retain_reservation_no_retry(self):
        with tempfile.TemporaryDirectory() as directory:
            ledger = Path(directory) / 'spending.jsonl'
            calls = []
            def fail(payload):
                calls.append(payload)
                raise TimeoutError('fake')
            with self.assertRaises(TimeoutError):
                OpenAIClient('fake', ledger, fail)('hello')
            self.assertEqual(len(calls), 1)
            self.assertAlmostEqual(spent(ledger), reservation('hello'))
            response = {'choices': [{'finish_reason': 'stop', 'message': {'content': 'answer'}}]}
            result = OpenAIClient('fake', ledger, lambda _: response)('hello')
            self.assertIsNone(result['input_tokens'])
            self.assertAlmostEqual(spent(ledger), 2 * reservation('hello'))

    def test_hosted_runner_with_fake_transport_only(self):
        from course_project.pipeline import QUESTION_IDS
        with tempfile.TemporaryDirectory() as directory:
            here = Path(directory)
            (here / 'results').mkdir()
            (here / '.env').write_text('OPENAI_API_KEY=fake-test-only')
            rows = [{'question': {'question_id': qid, 'question': 'cash', 'document_id': 'AMD_2022_10K'},
                     'evidence': [], 'retrieval_seconds': 0.01} for qid in QUESTION_IDS]
            calls = []
            def transport(_self, payload):
                calls.append(payload)
                text = 'draft' if len(calls) % 2 else json.dumps({'decision': 'ACCEPT', 'final_answer': 'draft'})
                return {'choices': [{'finish_reason': 'stop', 'message': {'content': text}}],
                        'usage': {'prompt_tokens': 100, 'completion_tokens': 20}}
            with patch('course_project.pipeline.HERE', here), patch('course_project.pipeline.dry_run', return_value=(rows, 0.1, 'fixture.json')), patch.object(OpenAIClient, '_request', transport):
                hosted_run(True)
            self.assertEqual(len(calls), 6)
            records = [json.loads(line) for line in next((here / 'results').glob('experiment-*.jsonl')).read_text().splitlines()]
            self.assertEqual(len(records), 7)  # metadata + checkpoint/final for each question
            self.assertEqual(records[1]['event'], 'baseline_saved')
            self.assertEqual(records[2]['final_answer'], 'draft')
            self.assertEqual(records[2]['verified_workflow_tokens'], 240)
            self.assertIn('api_latency_seconds', records[2]['baseline'])
            self.assertIn('api_latency_seconds', records[2]['verification'])
            self.assertAlmostEqual(spent(here / 'local/spending.jsonl'), 6 * cost(100, 20))

    def test_paid_execution_gate(self):
        with patch('course_project.pipeline.dry_run') as dry:
            with self.assertRaises(ValueError):
                hosted_run(False)
            dry.assert_not_called()
