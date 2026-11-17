import json
from types import SimpleNamespace
import unittest
from course_project.pipeline import passages, retrieve, prompt, parse_verification, run_pair

Q = {'question_id': 'test', 'question': 'cash', 'document_id': 'AMD_2022_10K', 'answer': 'SECRET_GOLD'}


class PipelineTests(unittest.TestCase):
    def page(self, text, index=0):
        return SimpleNamespace(text=text, page_index=index, page_label='', document_id='AMD_2022_10K',
                               source_filename='synthetic.pdf', source_sha256='abc', parser='fake', parser_version='1')

    def test_passages_preserve_figures_pages_and_empty(self):
        result = passages([self.page('Cash\n$4,835 -2.5%'), self.page('', 1), self.page('Other', 2)])
        self.assertEqual([p['page_index'] for p in result], [0, 2])
        self.assertEqual(result[0]['text'], 'Cash\n$4,835 -2.5%')
        self.assertEqual(passages([self.page('a b c d e')], 3, 1)[1]['text'], 'c d e')
        self.assertEqual(result, passages([self.page('Cash\n$4,835 -2.5%'), self.page('', 1), self.page('Other', 2)]))

    def test_retrieval_ranking_ties_and_no_matches(self):
        corpus = passages([self.page('cash', 1), self.page('cash', 0), self.page('debt', 2)])
        self.assertEqual([p['page_index'] for p in retrieve('cash', corpus)], [0, 1])
        self.assertEqual(retrieve('unknown', corpus), [])
        self.assertEqual(retrieve('cash', []), [])
        self.assertEqual(retrieve('cash', corpus), retrieve('cash', corpus))

    def test_verification_validation(self):
        for decision in ('ACCEPT', 'REVISE', 'ABSTAIN'):
            self.assertEqual(parse_verification(json.dumps({'decision': decision, 'final_answer': 'draft'}), 'draft')['decision'], decision)
        for bad in ('not json', '[]', '{"decision":"OTHER","final_answer":"x"}',
                    '{"decision":"ACCEPT","final_answer":"changed"}', '{"decision":"REVISE","final_answer":""}'):
            with self.assertRaises(ValueError):
                parse_verification(bad, 'draft')

    def test_pair_reuses_exact_draft_evidence_and_excludes_gold(self):
        evidence = passages([self.page('cash')])
        calls = []
        def client(text):
            calls.append(text)
            return {'text': 'draft' if len(calls) == 1 else json.dumps({'decision': 'ACCEPT', 'final_answer': 'draft'}),
                    'input_tokens': 2, 'output_tokens': 3}
        record = run_pair(Q, evidence, 0.1, client)
        self.assertEqual(len(calls), 2)
        payload = json.loads(calls[1].split('\n', 1)[1])
        self.assertEqual(payload['baseline_answer'], record['baseline']['text'])
        self.assertEqual(payload['evidence'], evidence)
        self.assertNotIn('SECRET_GOLD', ''.join(calls))
        self.assertEqual(record['verified_workflow_tokens'], 10)
        self.assertAlmostEqual(record['verified_workflow_seconds'], record['baseline_workflow_seconds'] + record['verification']['latency_seconds'])

    def test_failures_no_retry_and_unknown_usage(self):
        calls = []
        def failure(text):
            calls.append(text)
            raise RuntimeError('secret token must not be saved')
        record = run_pair(Q, [], 0, failure)
        self.assertEqual(len(calls), 1)
        self.assertEqual(record['verification']['error'], 'SkippedBaselineFailure')
        self.assertNotIn('secret token', json.dumps(record))
        record = run_pair(Q, [], 0, lambda _: {'text': 'invalid verifier JSON'})
        self.assertIn('error', record['verification'])
        self.assertIsNone(record['verified_workflow_tokens'])


if __name__ == '__main__':
    unittest.main()
