# Small course project: evidence verification in financial RAG

Status: planning only, November 17, 2026. No reduced pipeline, model calls, evaluation results, or paper exist yet.

This folder is the working home for a smaller semester deliverable. The original research code and documents remain intact for later work. The user explicitly authorized this separate scope; the parent documents' three-experiment requirements describe the larger project, not this deliverable. See [plan](implementation_plan.md) and [decision log](decision_log.md).

## Assignment and chosen scope

The instructor's informational page, supplied by the user, requests a paper of no more than 500 words, a small amount of working code with explanations, and a literature survey. Peer review occurs during final exam week. The final rubric, exact deadline, and whether references/code count toward the word limit remain unknown. The three-experiment design was the student's choice, not a requirement established by that page.

Our chosen demonstration asks: on a few financial questions, how does one evidence-verification pass change baseline answer correctness and support, and what latency/token overhead does it add?

- One existing report: provisionally AMD FY2022 Form 10-K.
- Three FinanceBench questions initially; at most five, selected and frozen before model runs without selecting for favorable answers or outcomes.
- Simple deterministic local retrieval, one baseline generation per question, then one verification call using the exact same ordered evidence and baseline answer.
- Verification accepts the unchanged answer, revises within that call, or abstains. No separate revision call or additional retrieval.
- Manual paired scoring; all failures and abstentions retained. Findings are exploratory, with no claim of broad reliability improvements.

System C, corrective retrieval, Spark, processing/scalability benchmarks, parallelism, dataset expansion, and production infrastructure are deferred to the larger project.

## Folder and shared dependencies

This is a separate workspace inside the repository, not a standalone copy. Future implementation, tests, and paper belong here. No empty implementation or paper is presented as completed.

| Location | Role |
|---|---|
| `README.md`, `implementation_plan.md`, `decision_log.md` | Current planning documents |
| `src/`, `tests/`, `paper.md` | Future reduced code, synthetic tests, and final paper; not created yet |
| `local/`, `results/`, `evaluation/` | Future ignored configuration/runtime inputs, generated records, and isolated evaluation labels/scores |
| `../src/extraction.py` | Shared existing `extract_pdf` / `PageRecord`; do not duplicate or modify for this task |
| `../requirements.txt` | Shared existing PyMuPDF pin; no new dependencies installed |
| `../data/pdfs/AMD_2022_10K.pdf` | Existing local source PDF; do not copy |
| `../data/financebench_open_source.jsonl` | Existing local benchmark; evaluation preparation only, never directly passed to inference |

Paths above are relative to this folder. Future commands should run from the repository root so shared imports resolve, and resolve input paths explicitly rather than depend on the shell's current directory. A checkout of this folder alone will need the shared extractor, dependency record, and separately obtained local inputs.

The nested `.gitignore` excludes reduced-project data, raw results, evaluation artifacts, and local configuration. Parent rules already exclude the existing `data/`, credentials, and Python caches. Review any public summary before publishing; nothing is uploaded or published by this setup.

## Next step and open choices

Implement local passage preparation and retrieval with synthetic tests first; no hosted calls are needed for that work. See the plan for proposed settings and a rough 8–12 hour remaining effort estimate.

Before hosted work, choose a provider/model and a hard spending limit, and authorize sending selected question text and retrieved report excerpts to that provider. Credentials stay outside source control. No provider, paid usage, or external transfer is authorized by this planning setup.
