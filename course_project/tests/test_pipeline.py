from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from course_project import pipeline
from course_project.pipeline import ABSTENTION, passages, retrieve, parse_verification, run_pair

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
        draft = '  Cash was $8 million.\n'
        evidence = [{'passage_id': 'p1'}, {'passage_id': 'p2'}]
        revised = {'decision': 'REVISE', 'final_answer': 'Cash was $9 million.', 'evidence_refs': ['p1', 'p2']}
        for value in ({'decision': 'ACCEPT', 'final_answer': draft},
                      {'decision': 'ABSTAIN', 'final_answer': ABSTENTION}, revised):
            with self.subTest(value=value):
                self.assertEqual(parse_verification(json.dumps(value), draft, evidence), value)

        invalid = [
            {'decision': 'OTHER', 'final_answer': 'x'},
            {'decision': 'ACCEPT', 'final_answer': draft.strip()},
            {'decision': 'ACCEPT', 'final_answer': draft, 'evidence_refs': ['p1']},
            {'decision': 'ABSTAIN', 'final_answer': ABSTENTION + ' The answer is yes.'},
            {'decision': 'ABSTAIN', 'final_answer': 'Yes.'},
            {'decision': 'REVISE', 'final_answer': revised['final_answer']},
            *({**revised, 'evidence_refs': refs} for refs in ([], ['invented'], ['p1', 'p1'], 'p1', [None])),
            *({**revised, 'final_answer': answer} for answer in
              ('', None, ' [p1] ', 'See passage p1.', 'N/A', 'We cannot determine the answer.',
               'There is insufficient evidence to answer.', ABSTENTION, draft.strip())),
        ]
        for raw in ['not json', '[]', '{"decision":"ABSTAIN","decision":"ACCEPT"}',
                    *(json.dumps(value) for value in invalid)]:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_verification(raw, draft, evidence)

    def test_real_frozen_amd_manifest_and_evidence(self):
        manifest_path = pipeline.HERE / 'local/questions.json'
        required = (manifest_path, pipeline.ROOT / 'data/financebench_open_source.jsonl',
                    pipeline.ROOT / 'data/pdfs/AMD_2022_10K.pdf')
        if not all(path.is_file() for path in required):
            self.skipTest('Local FinanceBench inputs and prepared manifest required')
        expected = [
            ('financebench_id_00222', ['a276633ea6540e6f86c18d21', '1629549da3d304e7bcd9689c',
                                       'd76156e484d95f7c370310ca'],
             '8537b15076a7e44ff6b837019258a34e4b602bde1b4fea748cd554127e7a0b48'),
            ('financebench_id_00563', ['66a8e4f513c6c560dd77d1c0', 'c3effe127ac4b42d52d8b0fd',
                                       'b3d878bffaf36cc0d3baec74'],
             '20ec4c54f6735920ef47413760521e4758b8dc378a3d56bc94fb02bfdea85fc1'),
            ('financebench_id_00757', ['d724b50aee5eaf8406b6ea5b', 'a91d8fb83de07c8b833b70a5',
                                       'e558fd426436592aaca3d479'],
             '775c3f2bc7d09d708d4b5e3a71c6b2f5ebaa5cd9ce3a65cbe47cf6f07d42f006'),
        ]
        with TemporaryDirectory() as directory:
            here = Path(directory)
            (here / 'local').mkdir()
            (here / 'local/questions.json').write_bytes(manifest_path.read_bytes())
            with patch.object(pipeline, 'HERE', here):
                records, _, filename = pipeline.dry_run()
            saved = json.loads((here / 'results' / filename).read_text())
        self.assertEqual(saved['benchmark_sha256'],
                         '048ad864ba081f3b2a08df8bb9bbf30f4734a01c43970e2ba2a38a90742992da')
        self.assertEqual(saved['source_sha256'],
                         'a3bd74088fae0ad4aa03d04998a1f4c64fd0b3c693841601b0ac49b46cf5c1f4')
        self.assertEqual(saved['settings'], {'window_words': 300, 'overlap_words': 50, 'top_k': 3})
        self.assertEqual(saved['records'], records)
        self.assertEqual([row['question'] for row in records], pipeline.question_manifest()['questions'])
        observed = [(row['question']['question_id'], [p['passage_id'] for p in row['evidence']],
                     sha256(json.dumps([p['text'] for p in row['evidence']], ensure_ascii=False).encode()).hexdigest())
                    for row in records]
        self.assertEqual(observed, expected)

    def test_pair_reuses_exact_draft_evidence_and_excludes_gold(self):
        evidence = passages([self.page('cash')])
        evidence[0].update(answer='GOLD_ANSWER', evidence_text='GOLD_ANNOTATION')
        calls = []
        draft = '  Cash was €9 million.\n'

        def client(text):
            calls.append(text)
            return {'text': draft if len(calls) == 1 else json.dumps({'decision': 'ACCEPT', 'final_answer': draft}),
                    'input_tokens': 2, 'output_tokens': 3}

        checkpoints = []
        record = run_pair(Q, evidence, 0.1, client, checkpoints.append)
        self.assertEqual(len(calls), 2)
        baseline, verification = (json.loads(text.split('\n', 1)[1]) for text in calls)
        self.assertEqual(record['baseline']['text'], draft)
        self.assertEqual(checkpoints[0]['baseline']['text'], draft)
        self.assertEqual(verification, {**baseline, 'baseline_answer': draft})
        self.assertEqual(verification['evidence'][0]['passage_id'], evidence[0]['passage_id'])
        for sentinel in ('SECRET_GOLD', 'GOLD_ANSWER', 'GOLD_ANNOTATION'):
            self.assertNotIn(sentinel, ''.join(calls))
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
        self.assertEqual(record['verification']['error_phase'], 'verification_output')
        self.assertEqual(record['verification']['text'], 'invalid verifier JSON')
        self.assertIsNone(record['verified_workflow_tokens'])

    def test_prepared_manifest_rejects_tampered_text_and_gold(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / 'data/financebench_open_source.jsonl'
            source.parent.mkdir()
            rows = [{'financebench_id': qid, 'doc_name': pipeline.DOCUMENT, 'question': f'Question {i}?',
                     'answer': 'EVALUATION_ONLY', 'evidence': [{'evidence_text': 'ANNOTATED_GOLD'}]}
                    for i, qid in enumerate(pipeline.QUESTION_IDS)]
            source.write_text('\n'.join(json.dumps(row) for row in reversed(rows)))
            with patch.multiple(pipeline, ROOT=root, HERE=root):
                pipeline.prepare()
                path = root / 'local/questions.json'
                manifest = json.loads(path.read_text())
                self.assertEqual(manifest, {
                    'benchmark_sha256': sha256(source.read_bytes()).hexdigest(),
                    'selection': 'first three exact-document records sorted by ID',
                    'questions': [{'question_id': row['financebench_id'], 'question': row['question'],
                                   'document_id': pipeline.DOCUMENT} for row in rows],
                })
                for change in ({'question': 'EVALUATION_ONLY'}, {'evidence': ['ANNOTATED_GOLD']}):
                    with self.subTest(change=change), patch('src.extraction.extract_pdf') as extract:
                        tampered = json.loads(json.dumps(manifest))
                        tampered['questions'][0].update(change)
                        path.write_text(json.dumps(tampered))
                        with self.assertRaisesRegex(ValueError, 'frozen runtime questions'):
                            pipeline.dry_run()
                        extract.assert_not_called()


if __name__ == '__main__':
    unittest.main()
