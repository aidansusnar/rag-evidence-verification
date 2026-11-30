# Evaluating Evidence Verification in Cloud-Based Financial RAG

This Cloud Computing project measures what one additional evidence-verification request changes on three FinanceBench questions from AMD’s FY2022 Form 10-K. Python extracts the filing and ranks passages locally with TF-IDF cosine similarity. OpenAI generates a baseline answer, then checks the exact saved answer against the same ordered passages. FinanceBench reference answers and annotations are reserved for evaluation.

## Results

Both conditions answered **1 of 3** questions correctly. Each condition’s sole substantive answer was fully supported by the supplied passages. Verification preserved the correct answer and one justified abstention. Its third response failed JSON parsing. The verification stage added **3.30 s** of mean API latency and **6,429 tokens** across three requests. The full six-request run cost an estimated **$0.00620**.

See the [sanitized results and reproduction details](course_project/results_summary.md) for the frozen sample, passage IDs, input checksums, and per-question measurements.

## Run locally

The code was tested with Python 3.14.6 and PyMuPDF 2.0 on macOS arm64. Run commands from the repository root. Install the pinned dependency with:

```bash
python -m pip install -r requirements.txt
```

Get the [FinanceBench JSONL](https://github.com/patronus-ai/financebench/blob/main/data/financebench_open_source.jsonl) and the AMD FY2022 filing PDF from the [FinanceBench filings directory](https://github.com/patronus-ai/financebench/tree/main/pdfs). Place them at:

- `data/financebench_open_source.jsonl`
- `data/pdfs/AMD_2022_10K.pdf`

Use the input checksums in the [results summary](course_project/results_summary.md#input-checksums) to confirm that your files match the scored run. Create the local question manifest once, then run the offline evidence check:

```bash
python -B -m course_project.pipeline prepare
python -B -m course_project.pipeline dry-run
```

`prepare` refuses to overwrite an existing manifest. If it already exists, start with `dry-run`. The dry run writes a new local evidence manifest and requires no API key.

Hosted inference is optional. It requires a POSIX environment, access to the configured model, and an `OPENAI_API_KEY` entry in the ignored `course_project/.env` file. The command `python -B -m course_project.pipeline run --allow-paid` starts a fresh run, sends the selected questions and passages to OpenAI, and can incur charges. Keep credentials and generated artifacts local.

## Test

```bash
python -B -m unittest discover -s course_project/tests -v
python -B -m unittest discover -s tests -p 'test_pdf_extraction.py' -v
```

The suites run offline. The real-data regression test skips if the benchmark, filing, or prepared question manifest is missing.

## Limitations and AI assistance

The results describe three questions, one filing, one model snapshot, and one scored run. The retrieved passages omitted the decisive evidence for two questions. API latency includes network and service time. Estimated cost uses reported tokens and the configured rates.

Codex performed the initial rubric scoring. One student reviewer subsequently agreed with the recorded outcomes after an interactive review that included passage summaries and some assistant guidance. Blinding was incomplete.
