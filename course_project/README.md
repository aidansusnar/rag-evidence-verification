# Small course project: evidence verification in financial RAG

Status: local retrieval and provider-independent A/B functions implemented and tested, November 17, 2026. Hosted provider integration is implemented; live execution and actual experiment results remain pending. Working title: **An Exploratory Case Study of Evidence Verification in Cloud-Hosted Financial RAG**.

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
| `pipeline.py`, `openai_client.py`, `tests/` | Local CLI, retrieval, OpenAI adapter, A/B records and ten local tests |
| `paper_outline.md` | Verified literature starting points, word budget, and peer-review checklist |
| `local/`, `results/`, `evaluation/` | Ignored runtime inputs and dry-run records; future spending records and isolated evaluation labels/scores |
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

`prepare` exports only three allowlisted runtime question fields to ignored `local/questions.json` and refuses to overwrite an existing file. It has already been executed; do not repeat it unless intentionally preparing a new input file. `dry-run` extracts the PDF, retrieves passages and saves prompts/provenance in a fresh timestamped ignored results file. It performs no inference and produces no answer-quality scores. Ten course tests and a real-data local dry run passed; the existing parser emitted its telemetry persistence warning.

Retrieval uses 300-word page-bounded windows with 50-word overlap, raw term-frequency TF-IDF cosine ranking and top three positive-scoring passages. IDF is `log((N+1)/(df+1))+1`; tokenization is lowercase ASCII alphanumeric sequences. Ties use PDF page index then word offset. Source text and page metadata are preserved. No semantic index or new dependency is needed.

The hosted adapter now uses OpenAI Chat Completions with `gpt-4.1-mini`, temperature 0, a 600-token output cap per call, a 60-second timeout, and zero automatic retries. Both conditions use these same settings. Credentials are read only from `course_project/.env` (`OPENAI_API_KEY`), without printing contents or evaluating shell expressions. The adapter uses the Python standard library, so no new dependency installation is needed.

After explicit approval to spend and transmit the selected questions/report excerpts, execute from the repository root:

```bash
python -m course_project.pipeline run --allow-paid
```

**Do not run this command until approval is given.** The $2 limit is a ceiling, not authorization. The program first performs a local dry run and checks cumulative local reservations. `run` without `--allow-paid` exits before loading credentials or making requests. Dry runs never load the key or call the API.

The ignored `local/spending.jsonl` ledger persists spending estimates across executions and tests that use this adapter. It reserves a conservative input-byte/output-cap allowance before each call, settles to provider-reported token cost when available, and retains reservations for unknown usage, failures or interruptions. Never delete/reset it between paid runs. An exclusive experiment lock prevents concurrent runs from racing the budget. This estimates this program's usage only; it cannot enforce an account-wide billing cap or account for other scripts. Rates must be rechecked before later experiments.

Price snapshot, checked November 17, 2026: $0.40/million input tokens and $1.60/million output tokens ([official model page](https://developers.openai.com/api/docs/models/gpt-4.1-mini)). Cached input is conservatively charged at the full input rate in estimates. Current dry-run estimate for six calls: approximately $0.0075, using a heuristic four UTF-8 bytes/input token and 300 output tokens/call. A deliberately loose preflight reservation of $0.5764 allows maximum output and an oversized verifier draft bound. Neither is a charge or guarantee of exact cost.

Timestamped ignored experiment JSONL records contain model/settings, pricing, provenance manifest reference, evidence, baseline checkpoint saved before verification, final paired records, per-call latency, provider token usage, logical A/B workflow totals and errors. The spending ledger counts generation once; B logical totals include generation plus verification. Unknown usage stays null. Failed generation skips verification; malformed or truncated verification is recorded as failure, without a retry. No hosted request or answer-quality evaluation has been executed yet. Ten local tests and the AMD dry run passed.

Cloud connection: local Python consumes remote hosted inference, measuring added request latency and tokens. Local text processing does not demonstrate distributed computing. Exact timing and usage fields are implemented in the A/B functions, but no remote measurements exist yet.

Provider/model selection and integration are authorized: OpenAI `gpt-4.1-mini`, with a $2 cumulative experiment ceiling. Paid execution and transmission of selected question/report excerpts still require explicit approval. No API calls have been made.

## Synchronization checkpoint (November 17, 2026)

The local implementation matches the approved three-case scope. Ten course tests, six shared extraction tests and a no-cost AMD dry run passed again. The real key was not opened or tested during this checkpoint; `.env` is ignored and untracked, and the loader is tested with fake credentials. Live credentials, account access and remote responses remain unverified until authorized execution.

Successful call records now distinguish `api_latency_seconds` (HTTP transport including response parsing) from `latency_seconds` (whole adapter call including budget bookkeeping). Logical A/B workflow totals use the latter plus retrieval; PDF preparation remains separate. Failed calls currently retain whole-call timing and an exception type; interrupted/truncated response usage may be available only in the budget ledger, not the paired result. Do not interpret absent token usage as zero.

The only runtime prerequisite still awaiting user action is explicit permission for the paid experiment and transmitting its selected question/report excerpts. Literature synthesis, actual evaluation, the paper, and final peer-review preparation are outstanding. Source acquisition URLs/dates and instructor word-count/rubric details remain documentation gaps, not additional infrastructure requirements. See [alignment checkpoint](alignment_checkpoint.md) for item-by-item evidence.
