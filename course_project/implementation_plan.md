# Reduced implementation plan

Post-run status · November 29, 2026. Local implementation, hosted execution, initial rubric v0.1 scoring, and student review are complete. The work sequence below preserves the original plan. See the [public results summary](results_summary.md), [run decision](decision_log.md#cp-007--2026-11-29--record-hosted-run-rubric-scores-and-budget-reconciliation), and [student review provenance](decision_log.md#cp-008--2026-11-29--record-completed-student-review).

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
| 5. Course write-up | Review relevant primary papers, verify citations, and present the findings with runnable code and recorded output. The final rubric superseded the original 500-word planning limit. | 1.5–3 h |

The original full reduced-project estimate was 8–12 focused hours. Steps 1–4 have run records, initial scores, and a completed student review. The [offline demo](README.md#reproduce-the-recorded-results-offline) uses the public subset of those measurements and scores.

## Minimal runtime records

Store local JSON/JSONL using the standard library. Record source and question IDs/hashes, passage settings, ordered passage IDs/text, prompt versions, model/settings, code revision/dirty state, execution date, original A answer, B decision/final answer, revision passage IDs, and explicit failures. The runtime manifest uses only the allowlisted question fields from the local benchmark. Use benchmark labels only for manual scoring after inference. See the [verifier contract](pipeline.py#L81) and [request recording](pipeline.py#L284).

Use monotonic timers for retrieval, generation, and verification. A time = retrieval + generation. B time = A time + verification. Keep one-time PDF preparation separate. Record HTTP `api_latency_seconds` separately from whole-call `latency_seconds`, which includes bookkeeping. Preserve each available provider token count independently and retain null for missing usage. B logical tokens include A plus verification. Billing counts shared generation once. Cost is optional and requires a verified pricing source and date.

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

The [paper outline](paper_outline.md) lists relevant primary papers and the clarified prose and code requirements. Use the [results summary](results_summary.md) for the observed outcomes, overhead, and measurement limits.

## Remaining reproducibility and submission checks

- Use the saved artifacts and frozen rubric for analysis. CP-007 records the authorized scope, 401 attempt, connectivity test and six-request run.
- Keep the initial AI-assisted evaluation and completed student worksheet as separate records. Describe the review as single-student and incompletely blinded. The observed aggregate scores and operational failure are unchanged.
- The local archive records source and input hashes and identifies the original artifacts. The [public input checksums](results_summary.md#input-checksums) support offline retrieval. Confirm upstream revision and redistribution permissions before sharing original inputs.
