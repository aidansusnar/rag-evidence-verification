# Broader research status snapshot

This November 13, 2026 snapshot records the broader research project at the extraction milestone. The separate [DSCI-D 416 course experiment](../course_project/README.md) subsequently reached a scored hosted run and includes its own CLI, results, and offline reproduction.

## Repository milestone (November 12 audit baseline)

Branch `main`; local remote-tracking refs include `origin/main` and `origin/HEAD`. HEAD at audit start: `cb38732` (evaluation protocol documentation). Prior milestones: `300217e` decision-log update, `5c884a4` agent guidelines/decision log, `0cded00` initial agent/log files, `8aa5b69` implementation roadmap. Remote synchronization was not checked; no fetch, commit or push occurred. Working tree was clean before this documentation task.

## Observed functionality

| State | Evidence |
|---|---|
| Implemented and executed diagnostic | `tests/test_extraction.py` loads benchmark JSONL, filters source identifiers, extracts PDF text, and checks normalized gold-evidence matches |
| Verified on this audit | `python tests/test_extraction.py` exited 0; 150 records; AMD 121 pages / 7 exact-document questions; PepsiCo 503 pages / 5 questions; nonempty first-page text; evidence matches mixed |
| Partial preparation | Local inputs exist; privacy/output ignore rules exist; diagnostic is manual and has no assertions |
| Historical claim, not independently rechecked | AMD quick-ratio manual reproduction in scope/README |
| Implemented extraction | `src/extraction.py`: immutable raw page records, source ID/filename/checksum, zero-based indexes, embedded labels, parser/version, explicit failures |
| Verified November 13 | Six synthetic unit tests pass; new extractor reads 121 AMD and 503 PepsiCo pages with metadata checks |
| Dependency record | `requirements.txt` pins the already-installed PyMuPDF 2.0; no installation performed |
| Empty placeholders | `src/__init__.py`, `.env.example`; `results/.gitkeep` is the only result artifact |
| Documented, not implemented | Normalization/chunking, embeddings/index/retrieval, hosted inference, A/B/C, evaluation, metrics/run storage, all experiment runners |
| Missing | Architecture PNG, executable run configuration, frozen question/development manifest, a full pipeline environment and reproducible experiment outputs |
| Not verifiable here | Course assignment/grading requirements, permission review, historical manual calculation procedure, cloud deployment and remote branch freshness |

The diagnostic prints gold answers/evidence. Run it for local inspection only; do not feed its output to runtime prompts. It has no assertions and is not a pipeline test suite. It produced stderr output during this run; exit success does not establish warning-free extraction. The November 12 audit added no tests. The November 13 extraction implementation adds six synthetic tests in `tests/test_pdf_extraction.py`; these do not load research data.

## Commands and environment

Executed successfully: `python --version` (3.14.6), PyMuPDF availability check, and `python tests/test_extraction.py` with installed PyMuPDF and existing local inputs. These observations do not establish a supported version matrix. No dependency installation occurred.

Also executed November 13: `python -m unittest discover -s tests -p 'test_pdf_extraction.py' -v` (six passed), plus full extraction/metadata smoke checks on both pilot PDFs. The installed parser is PyMuPDF 2.0; Python remains 3.14.6. The environment emits a telemetry-ID persistence warning without preventing extraction.

Not available: RAG CLI, experiment/evaluation/scalability commands, model configuration or complete requirements installation. Do not invent invocation examples for them. See [reproducibility](reproducibility.md) for preparation and required future records.

## Open decisions and next task

Scope approval is recorded in [DL-002](decision_log.md). Still open: assignment requirements/deadline, provider/model/budget, embedding and retrieval parameters, five-question development IDs and overlap disclosure, sufficiency/correction/merge rules, prompts, timeout/retry limits, evaluator, dataset provenance/permissions and scalability environment/workload sizes. Preserve one-call verification with revision inside that call unless an explicit protocol change is approved.

Extraction is implemented; see [DL-003](decision_log.md). Next implementation task: define and implement deterministic normalization/chunking with document/page provenance, preserving financial figures and inspecting table behavior. Keep the current two-report pilot. Additional reports are optional; repeated-document processing workloads must be labeled as volume tests, not diverse corpora. Hosted-model choices need not block this local processing work.
