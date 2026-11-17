# Literature and paper preparation

This is an outline, not a completed paper. No experiment findings or conclusions exist.

## Literature survey starting points

Primary paper abstracts and bibliographic details verified November 17, 2026; deeper reading remains before final synthesis.

- Lewis et al. (2020), [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401). Introduces generation combining model parameters with retrieved external memory. Use for RAG context; this course demo does not reproduce its training or neural retrieval.
- Islam et al. (2023), [FinanceBench: A New Benchmark for Financial Question Answering](https://arxiv.org/abs/2311.11944). Provides financial QA questions, answers and evidence and examines limitations of LLM configurations. Use to explain dataset choice; do not compare our three cases as if they reproduce the paper's full evaluation.
- Min et al. (2023), [FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation](https://arxiv.org/abs/2305.14251). Examines factual reliability by separating claims and checking support against knowledge sources. Use to motivate evidence grounding and separating correctness from support; our manual ordinal rubric is not the FActScore metric or an implementation of its evaluator.

Read methods and limitations, then synthesize how retrieval, factual errors, and evidence checking motivate this experiment. These sources provide background, not proof that the proposed verifier works.

## Proposed 500-word allocation

| Content | Maximum target |
|---|---:|
| Motivation and brief literature context | 85 |
| Three-case dataset, retrieval and controlled A/B method | 120 |
| Cloud API connection and latency/token measurement | 55 |
| Actual findings and one representative outcome, after execution | 80 |
| Limitations and qualified interpretation | 55 |
| Title, references and buffer | 105 |

Use at most 500 total words conservatively until the instructor clarifies references and code treatment. Findings remain unwritten until the hosted experiment and manual scoring are complete. Do not force an improvement claim; unchanged answers, failures or harmful revisions are reportable.

## Submission and peer-review checklist

- Confirm exact deadline, final rubric and whether code/references count toward 500 words.
- Complete the approved six-call experiment with failures preserved; score A and B separately using the frozen manual rubric.
- Create one small paired-results table from saved records, showing denominators and abstentions.
- Explain a short code excerpt showing A's saved draft passed to B with identical evidence; verify it matches the working implementation.
- Cite primary sources and disclose three cases, one report, prior question exposure, single reviewer, table/lexical limitations and model variability.
- Review public artifacts for credentials and redistribution permissions; raw labels, PDFs and run records remain local.
- Make the code/run instructions understandable to peers and complete the course's peer reviews when assigned.
