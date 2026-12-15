# Literature and paper preparation

Writing notes for the completed November 29, 2026 experiment. Use the [public results summary](results_summary.md), [offline demonstration](README.md#reproduce-the-recorded-results-offline), and [student review provenance](decision_log.md#cp-008--2026-11-29--record-completed-student-review).

## Literature survey starting points

Primary paper abstracts and bibliographic details verified November 17, 2026; deeper reading remains before final synthesis.

- Lewis et al. (2020), [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401). Introduces generation combining model parameters with retrieved external memory. Use for RAG context; this course demo does not reproduce its training or neural retrieval.
- Islam et al. (2023), [FinanceBench: A New Benchmark for Financial Question Answering](https://arxiv.org/abs/2311.11944). Provides financial QA questions, answers and evidence and examines limitations of LLM configurations. Use to explain dataset choice; do not compare our three cases as if they reproduce the paper's full evaluation.
- Min et al. (2023), [FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation](https://arxiv.org/abs/2305.14251). Examines factual reliability by separating claims and checking support against knowledge sources. Use to motivate evidence grounding and separating correctness from support; our manual ordinal rubric is not the FActScore metric or an implementation of its evaluator.

Read methods and limitations, then synthesize how retrieval, factual errors, and evidence checking motivate this experiment. These sources provide background, not proof that the proposed verifier works.

## Historical 500-word allocation

| Content | Maximum target |
|---|---:|
| Motivation and brief literature context | 85 |
| Three-case dataset, retrieval and controlled A/B method | 120 |
| Cloud API connection and latency/token measurement | 55 |
| Actual findings and one representative outcome, after execution | 80 |
| Limitations and qualified interpretation | 55 |
| Title, references and buffer | 105 |

The final rubric superseded this planning allocation. It calls for 600–800 words of explanatory prose, excluding references, source code, and code output. Begin with Purpose, end the explanatory prose with Conclusion, and include executable source, actual output, and academic references in the PDF.

## Provisional submission layout

Use a short literature synthesis and paired method, then report outcomes, latency, token use, and limitations. The [results summary](results_summary.md#figures) links both figures. Explain baseline checkpointing and evidence reuse with the pipeline excerpt, and show the standalone offline demonstration with captured output.

## Reporting notes

- Preserve the scored denominators, abstentions, and the customer-concentration parser failure.
- Cite primary sources and disclose three cases, one report, prior question exposure, one student reviewer with incomplete blinding, table and lexical limitations, and model variability.
- Keep raw labels, PDFs, and run records local.
