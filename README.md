# Evaluating Evidence Verification in Cloud-Based Financial RAG

## Completed DSCI-D 416 experiment

The [course project](course_project/README.md) compares standard and evidence-verified RAG on three FinanceBench questions from AMD’s FY2022 Form 10-K. Python extracted 121 pages into 286 passages and ranked them locally with TF-IDF cosine similarity. For each question, OpenAI generated one baseline answer. The verifier received that exact saved draft and the same ordered passages in one additional request.

Both conditions answered **1 of 3** questions correctly. Each condition’s sole substantive answer was fully supported by the supplied passages. The baseline abstained twice. Verification preserved the correct answer and the quick-ratio abstention. The customer-concentration verifier response returned HTTP 200, then failed JSON parsing. Verification added **3.30 seconds** of mean API latency and **6,429 tokens**. The six-request run cost an estimated **$0.00620**. [Results and input checksums](course_project/results_summary.md) · [Latency figure](course_project/figures/api_latency.png) · [Token figure](course_project/figures/token_usage.png)

## Reproduce the recorded results offline

From the repository root, run:

```bash
python -B course_project/scripts/reproduce_results.py
```

The demo needs Python 3’s standard library and the adjacent [metrics file](course_project/scripts/recorded_metrics.json). It summarizes saved rubric scores and recalculates timing means, token totals, and estimated cost from run `20261129T234510795704Z`. It uses historical measurements and runs without credentials, the benchmark, or the filing. [Captured console output](course_project/scripts/reproduce_results_output.txt)

The paper’s Appendix A uses a self-contained `offline_results_reproduction.py` with embedded measurements. The repository demo reads `recorded_metrics.json` and also reports mean workflow time.

## Run locally

To reproduce **PDF extraction and retrieval**, use a Git clone and run the commands from its root. The tested environment is Python 3.14.6 and PyMuPDF 2.0 on macOS arm64.

```bash
python -m pip install -r requirements.txt
```

Download the [FinanceBench JSONL](https://github.com/patronus-ai/financebench/blob/main/data/financebench_open_source.jsonl) and [AMD FY2022 filing](https://github.com/patronus-ai/financebench/blob/main/pdfs/AMD_2022_10K.pdf) to these local paths:

- `data/financebench_open_source.jsonl`
- `data/pdfs/AMD_2022_10K.pdf`

Check their [SHA-256 digests](course_project/results_summary.md#input-checksums), then prepare the three runtime questions and run retrieval:

```bash
python -B -m course_project.pipeline prepare
python -B -m course_project.pipeline dry-run
```

Run `prepare` once. If the question manifest already exists, start with `dry-run`. The dry run writes a local evidence manifest and needs no API key.

Run the offline test suites from the same checkout:

```bash
python -B -m unittest discover -s course_project/tests -v
python -B -m unittest discover -s tests -p 'test_pdf_extraction.py' -v
```

The real-data regression test skips if the benchmark, filing, or prepared manifest is missing. The hosted-runner test uses a fake transport and a temporary ledger.

## Historical hosted inference

The scored run used `gpt-4.1-mini` through OpenAI’s HTTPS Chat Completions API. The [pipeline](course_project/pipeline.py) records checkpoints and validates the verifier response. The [API client](course_project/openai_client.py) records request timing, usage, failures, and estimated cost.

The hosted command `python -B -m course_project.pipeline run --allow-paid` starts a fresh run and can incur charges. It requires the prepared local inputs, a POSIX environment, model access, and an `OPENAI_API_KEY` entry in the ignored `course_project/.env` file. It sends the selected questions and passages to OpenAI. OpenAI lists January 14, 2027 as the model’s shutdown date. [Provider lifecycle schedule](https://developers.openai.com/api/docs/deprecations)

## Limitations and scoring provenance

The results describe three questions, one filing, one model snapshot, and one scored run. Retrieval omitted decisive evidence for two questions. API latency includes network and service time. Estimated cost uses reported tokens and the configured rates. The [results summary](course_project/results_summary.md) records the timing boundaries and the historical source-revision qualification.

FinanceBench reference answers and annotations were reserved for evaluation. Codex performed the initial rubric scoring. One student reviewer agreed with the recorded outcomes after an interactive review that included passage summaries and some assistant guidance. Blinding was incomplete. [Scoring provenance](course_project/decision_log.md#cp-008--2026-11-29--record-completed-student-review)

## Future research

The broader [research scope](docs/project_scope.md) and [experiment plan](docs/experiment_plan.md) describe a proposed 12-question A/B/C study, adaptive retrieval, and a document-processing scalability comparison with sequential Python, parallel Python, and local PySpark. These are future research plans. The course experiment used local lexical retrieval and hosted inference.
