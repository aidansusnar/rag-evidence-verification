# Small course project: evidence verification in financial RAG

Status: local retrieval and provider-independent A/B functions implemented and tested, November 17, 2026. Hosted provider integration and actual experiment results remain pending. Working title: **An Exploratory Case Study of Evidence Verification in Cloud-Hosted Financial RAG**.

This folder is the working home for a smaller semester deliverable. The original research code and documents remain intact for later work. The user explicitly authorized this separate scope; the parent documents' three-experiment requirements describe the larger project, not this deliverable. See [plan](implementation_plan.md) and [decision log](decision_log.md).

## Assignment and chosen scope

The instructor's informational page, supplied by the user, requests a paper of no more than 500 words, a small amount of working code with explanations, and a literature survey. Peer review occurs during final exam week. The final rubric, exact deadline, and whether references/code count toward the word limit remain unknown. The three-experiment design was the student's choice, not a requirement established by that page.

Our chosen demonstration asks: on a few financial questions, how does one evidence-verification pass change baseline answer correctness and support, and what latency/token overhead does it add?

- One existing report: AMD FY2022 Form 10-K.
- Exactly three FinanceBench questions, selected by ascending exact-document question ID before model runs: `financebench_id_00222`, `financebench_id_00563`, `financebench_id_00757`. Selection did not inspect reference answers or outcomes.
- Simple deterministic local retrieval, one baseline generation per question, then one verification call using the exact same ordered evidence and baseline answer.
- Verification accepts the unchanged answer, revises within that call, or abstains. No separate revision call or additional retrieval.
- Manual paired scoring; all failures and abstentions retained. Findings are exploratory, with no claim of broad reliability improvements.

System C, corrective retrieval, Spark, processing/scalability benchmarks, parallelism, dataset expansion, and production infrastructure are deferred to the larger project.

## Folder and shared dependencies

This is a separate workspace inside the repository, not a standalone copy. Implementation, tests, and writing preparation live here. No final paper or experiment conclusions have been produced.

| Location | Role |
|---|---|
| `README.md`, `implementation_plan.md`, `decision_log.md` | Current planning documents |
| `pipeline.py`, `tests/test_pipeline.py` | Local CLI, retrieval, provider-independent A/B functions and five synthetic tests |
| `paper_outline.md` | Verified literature starting points, word budget, and peer-review checklist |
| `local/`, `results/`, `evaluation/` | Future ignored configuration/runtime inputs, generated records, and isolated evaluation labels/scores |
| `../src/extraction.py` | Shared existing `extract_pdf` / `PageRecord`; do not duplicate or modify for this task |
| `../requirements.txt` | Shared existing PyMuPDF pin; no new dependencies installed |
| `../data/pdfs/AMD_2022_10K.pdf` | Existing local source PDF; do not copy |
| `../data/financebench_open_source.jsonl` | Existing local benchmark; evaluation preparation only, never directly passed to inference |

Paths above are relative to this folder. Future commands should run from the repository root so shared imports resolve, and resolve input paths explicitly rather than depend on the shell's current directory. A checkout of this folder alone will need the shared extractor, dependency record, and separately obtained local inputs.

The nested `.gitignore` excludes reduced-project data, raw results, evaluation artifacts, and local configuration. Parent rules already exclude the existing `data/`, credentials, and Python caches. Review any public summary before publishing; nothing is uploaded or published by this setup.

## Next step and open choices

Local preparation and retrieval are implemented. Run from the repository root with the existing Python/PyMuPDF environment (shared dependency record: `requirements.txt`):

```bash
python -m unittest discover -s course_project/tests -v
python -m course_project.pipeline prepare
python -m course_project.pipeline dry-run
```

`prepare` exports only three allowlisted runtime question fields to ignored `local/questions.json` and refuses to overwrite an existing file. It has already been executed; do not repeat it unless intentionally preparing a new input file. `dry-run` extracts the PDF, retrieves passages and saves prompts/provenance in a fresh timestamped ignored results file. It performs no inference and produces no answer-quality scores. Five synthetic tests and a real-data local dry run passed; the existing parser emitted its telemetry persistence warning.

Retrieval uses 300-word page-bounded windows with 50-word overlap, raw term-frequency TF-IDF cosine ranking and top three positive-scoring passages. IDF is `log((N+1)/(df+1))+1`; tokenization is lowercase ASCII alphanumeric sequences. Ties use PDF page index then word offset. Source text and page metadata are preserved. No semantic index or new dependency is needed.

The shared A/B functions have only been tested with fake client responses. There is **no hosted execution command yet**: the prompt explicitly requires provider/model selection before provider-specific integration. Once chosen, add one adapter and a documented run command with bounded timeout/output limits, append-only records, and explicit permission for paid calls. No credentials should be pasted into chat.

Cloud connection: local Python consumes remote hosted inference, measuring added request latency and tokens. Local text processing does not demonstrate distributed computing. Exact timing and usage fields are implemented in the A/B functions, but no remote measurements exist yet.

Before hosted work, choose a provider/model and a hard spending limit, and authorize sending selected question text and retrieved report excerpts to that provider. Credentials stay outside source control. No provider, paid usage, or external transfer is authorized by this planning setup.
