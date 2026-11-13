# Reproducibility

Current state (November 13, 2026): reusable extraction implemented and tested; normalization/chunking and later pipeline stages remain planned. No reproducible A/B/C experiment command or frozen environment exists yet. See [status](current_status.md) for executed checks and [protocol](evaluation_protocol.md) for measurement rules.

## Existing local preparation

Run from repository root with Python and PyMuPDF already available:

```bash
python --version
python tests/test_extraction.py
```

Expected inputs, excluded from Git:

```text
data/financebench_open_source.jsonl
data/pdfs/AMD_2022_10K.pdf
data/pdfs/PEPSICO_2022_10K.pdf
```

The diagnostic reads reference answers and annotated evidence for manual inspection; its output is evaluation-only and not a generation input. Success means the script executed, not that extraction/retrieval accuracy passed assertions. No installation was performed during the audit. The README's `python -m pip install pymupdf` is a preparation instruction, not a frozen dependency environment. `requirements.txt` now pins the existing PyMuPDF 2.0 parser, tested with Python 3.14.6; it does not provision future pipeline stages. `.env.example` remains empty. Credentials/configuration keys are not finalized. Never print `.env`, embed keys in prompts, or publish logs containing secrets.

## Reusable extraction tests and installation

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -p 'test_pdf_extraction.py' -v
```

The installation command is provided for setup; no installation was performed during this implementation. Six synthetic tests passed using the already-installed parser. Targeted discovery avoids importing the historical diagnostic, which performs local-data inspection at import time. A separate smoke check extracted 121 AMD and 503 PepsiCo pages, validating contiguous page indexes and document/checksum metadata without reading gold labels. No extraction output was written to disk. The local parser emits a telemetry-ID persistence warning; extraction and tests succeeded despite it.

See README for the Python API. Records include a checksum of the exact input bytes and parser version; no OCR or automatic normalization is performed. The initial corpus remains the two existing reports. Repeated workloads may increase processing volume, but cannot establish report diversity.

## Provenance and evaluation subset

FinanceBench origin is linked in README; source reports are AMD and PepsiCo FY2022 Form 10-K. Exact source URLs, retrieval dates, benchmark revision, PDF hashes and permission review are not recorded and must be supplied before evaluation. Existing files were not downloaded, copied or uploaded by this task.

Create a local manifest containing exact source IDs, checksums, URLs/dates, parser/version, page counts and exact benchmark question IDs. Select by exact document IDs, not loose company substring matches. Verify 7 AMD and 5 PepsiCo records. Freeze five development IDs and disclose any overlap with the 12-question evaluation set; do not describe a tuned-on question as held out. Keep gold answers and evidence annotations in an evaluation-only artifact. Runtime input should contain only question ID/text and permitted source metadata.

## Required before reproducible experiments

1. Record OS, CPU/core count, memory, Python and package versions; pin a tested dependency set when implementations exist. Check Java/PySpark compatibility before proposing installation. No dependencies are installed by this documentation task.
2. Freeze extraction/normalization/chunking, embedding revision, index settings and question-to-document mapping. Record deterministic seeds and source hashes.
3. Freeze provider/model revision, model settings, prompt versions/hashes, sufficiency/corrective policy, timeout/retry limits, budget and pricing snapshot. The current verifier revises within its one call.
4. Implement and test control/leakage boundaries. Preserve A's ordered evidence and initial draft for B; C stores its own final evidence. Log failures, unknown usage and all billed request attempts.
5. Run one common workload for Experiments 1 and 3, storing raw outputs and stage events under ignored `results/`; evaluate separately with gold labels and unchanged rubrics. Record code revision and dirty state, run/config IDs, evaluator, scoring notes and all denominators.
6. For Experiment 2, freeze workload manifests, repeats versus genuine reports, workers, timing/cache boundaries and repetitions; validate equivalent outputs before comparing elapsed time and throughput. Record resource metrics only where measurable.
7. Generate tables from stored records, not new model calls. Archive local run manifests, configuration, environment and analysis instructions; publish only reviewed, non-sensitive summaries with redistribution permission.

Future CLI/config filenames and commands must be documented when implemented and tested. Actual cloud deployment is optional; local Spark results must be labeled local. Do not claim a reproduction of experiments until these artifacts and executed commands exist.
