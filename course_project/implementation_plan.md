# Reduced implementation plan

Version 0.2 · November 17, 2026. Local preparation, retrieval, prompts and provider-independent paired-call functions now exist in `pipeline.py`; five synthetic tests and the local AMD dry run passed. OpenAI integration is now implemented and tested with mocked transport; real inference, scoring and paper remain pending. The sections below retain the plan; this status distinguishes completed local work from future hosted work.

## Retrieval and reproducibility

Reuse `src.extraction.extract_pdf` from the repository root. Preserve document ID, PDF checksum, parser/version, zero-based page index, embedded label, and original text. Normalization may collapse whitespace for matching but must retain signs, decimal points, percentages, currencies, and financial values in supplied evidence. No OCR or table reconstruction is planned; inspect table fragments and report limitations.

Implemented settings: page-bounded windows of 300 whitespace-delimited words with 50-word overlap; top three passages. Never merge across pages. Empty pages produce no passages. Give passages stable IDs derived from source checksum, page index, window position, and settings. Store their exact text and order.

Use Python standard-library tokenization and cosine similarity over TF-IDF term weights calculated across this single report's passages. Lowercase alphanumeric retrieval tokens; keep the evidence text intact. Freeze the tokenization and weighting formula in code/configuration before runs. Break equal scores by page index then window position. Return no evidence when every score is zero. This requires no embedding downloads, vector database, or new retrieval package.

Lexical retrieval can miss synonyms and split financial tables. These are limitations to observe, not reasons to add a retrieval stack. Inspect extraction and passage boundaries independently of gold annotations. Do not hand-select gold pages, rewrite queries from reference answers, or replace unsuccessful retrieved passages. Any development changes or prior exposure to questions must be disclosed; this is not a held-out benchmark.

## Work sequence and effort

| Step | Deliverable and completion condition | Estimate |
|---|---|---|
| 1. Freeze inputs | Confirm AMD source and provenance; choose three questions by stable ID order among exact-document matches, without inspecting labels; store IDs, PDF/benchmark hashes and selection rule. The finalized course scope fixes exactly three questions. Export runtime fields through an explicit allowlist: ID, question text, document ID. Keep labels in a separate evaluation-only artifact. | 0.5–1 h |
| 2. Local processing/retrieval | Implement passage preparation and ranking here using the shared extractor; freeze settings; inspect financial text; test deterministic ranking, page provenance, empty/zero-match cases and figure preservation with synthetic fixtures. | 2–3 h |
| 3. A/B demonstration | After provider/budget/transfer authorization, implement one small inference adapter and runner. Freeze prompts, model/settings and token limits. Generate A once; B consumes its saved exact draft and ordered evidence. Test gold-field exclusion, exact A/B reuse and accept/revise/abstain handling with fake responses. | 2–3 h |
| 4. Run and score | Run all frozen questions once, score manually after outputs are saved, and create a small paired table. Preserve failures; do not rerun to obtain nicer results. | 1–2 h |
| 5. Course write-up | Review a few relevant primary papers, verify citations, write at most 500 words and a small explained code example; check final rubric/deadline and word-count rules when available. | 1.5–3 h |

The original full reduced-project estimate was 8–12 focused hours; local implementation and mocked integration are now complete. Remaining work is authorized execution, manual scoring and the literature/paper/peer-review deliverables; API failures or rubric changes may add time. Three questions are the default time-saving choice. Do not expand scope because outcomes are unchanged or inconclusive.

## Minimal runtime records

Store local JSON/JSONL using the standard library. Record source and question IDs/hashes, passage settings, ordered passage IDs/text, prompt versions, model/settings, code revision/dirty state, execution date, original A answer, B decision/final answer, and explicit failures. Evaluation labels and scores stay in separate files and are read only after inference ends.

Use monotonic timers for retrieval, generation, and verification. A time = retrieval + generation; B time = A time + verification. Keep one-time PDF preparation separate. Record HTTP `api_latency_seconds` separately from whole-call `latency_seconds` (including bookkeeping). Record provider-reported input/output tokens per call; missing usage is unknown, not zero. B logical tokens include A plus verification, but actual billing counts shared generation once. Cost is optional and requires a verified pricing source/date.

For exactly three questions, plan six successful hosted calls total, with no separate revision call. Proposed initial policy: no automatic retries; finite provider timeout and output-token cap chosen before execution. Log failed attempts and any later authorized rerun separately. A generation failure prevents that question's verifier call and remains in the final table. Malformed verifier output is a failure, not an invented decision.

## Manual rubric v0.1

Use the parent project's scoring definitions, condensed here. Freeze this rubric before inspecting generated outputs; the verifier is not the evaluator.

| Measure | Scores and criteria |
|---|---|
| Correctness | 1: factually equivalent to reference and answers the question; 0: material error or essential omission; N/A: explicit abstention. Check units, fiscal period, calculation and reasonable question-specific rounding; no blanket tolerance. |
| Support from supplied passages | 2: all material claims and necessary arithmetic supported; 1: partial support without direct contradiction; 0: central claim unsupported or contradicted; N/A: abstention. Gold evidence cannot substitute for the actual retrieved passages. |
| Outcome | Record accept/revise/abstain, plus whether an abstention was appropriate or unnecessary based on supplied evidence. A tentative substantive guess is not an abstention. |

For each A/B answer, record scores, passage IDs, evaluator/date and a short rationale. Report per-question results and counts of improved/unchanged/worsened outcomes; do not collapse correctness and support into one score. Report correct/total frozen questions, substantive answers/total, abstentions/total and failures/total. Failures and abstentions are not correct for the all-question denominator. Any support summary excludes abstentions/failures and states its denominator; zero eligible cases is N/A. Single-reviewer judgment, previously inspected AMD examples, lexical retrieval, and tiny sample size limit interpretation.

## Literature and paper

Start with the RAG and FinanceBench references already listed in the parent README; verify the primary papers before citing or summarizing them. No literature review has been completed here. Aim for a brief motivation, method, actual observed paired outcomes/overhead, and limitations with references. Until the instructor clarifies exclusions, conservatively keep the full submitted prose and references within 500 words; confirm treatment of the code example.

## Decisions needed before hosted execution

- Selected: OpenAI gpt-4.1-mini; $2 cumulative ceiling. Implementation and cost estimate are documented in README; live API access has not been tested.
- Permission to transmit the selected questions and report excerpts to that provider; local materials remain local until explicitly authorized.
- Configured: 60-second timeout, 600-token output cap, temperature 0 for both conditions, no automatic retries.
- Exact submission date, final rubric, and word-count treatment of references/code when available. These do not block local processing work.

No installation, hosted call, or upload occurred. Executed local commands are documented in README. OpenAI gpt-4.1-mini was selected and integrated with a $2 ceiling, shared temperature/output settings, secure local key loading and no automatic retries; paid execution remains unapproved. See `paper_outline.md` for verified reference starting points and the writing plan. Source URLs/retrieval dates and redistribution review still require provenance confirmation; no dataset is published.
