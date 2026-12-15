# Alignment checkpoint — November 17, 2026

> This is a historical pre-run checkpoint. See the [completed results](results_summary.md) and [offline demonstration](README.md#reproduce-the-recorded-results-offline) for the current course record. The first-run steps and paper-length estimate below preceded the hosted experiment and the clarified rubric.

The supplied synchronization prompt and course folder agree: exactly three AMD questions, lexical retrieval, one baseline plus one verifier call per question, OpenAI gpt-4.1-mini, $2 ceiling, no paid execution yet. The larger research roadmap is deferred, not removed.

| # | Check | Status | Observed evidence / limit |
|---|---|---|---|
| 1 | Course isolation | VERIFIED COMPLETE | Course implementation, tests, documentation and ignored outputs reside here; shared extractor/data are explicit dependencies. This folder alone is not a standalone checkout. |
| 2 | Implemented code | VERIFIED COMPLETE | `pipeline.py` provides preparation, windows, TF-IDF cosine ranking, prompts, paired orchestration, records and CLI; `openai_client.py` provides transport, key loading and spending ledger. Live behavior not yet validated. |
| 3 | PDF extraction | VERIFIED COMPLETE | Shared `../src/extraction.py`: six synthetic tests passed and real AMD dry run produced 286 passages. Parser telemetry persistence warning remains nonfatal. |
| 4 | Deterministic retrieval | VERIFIED COMPLETE | 300-word windows, overlap 50, top three positive cosine scores, page/offset tie-breaking; synthetic tests pass. This proves mechanics, not relevance for every question. |
| 5 | Selected questions | VERIFIED COMPLETE | `pipeline.py` and ignored `local/questions.json` agree on financebench_id_00222, financebench_id_00563, financebench_id_00757; runtime schema checked. Selection uses first three ascending exact-document IDs. |
| 6 | Same model/settings | VERIFIED COMPLETE | Both stages use MODEL=gpt-4.1-mini, temperature=0, max_completion_tokens=600, timeout=60 seconds, no automatic retries. Tested payloads, not a live account. |
| 7 | .env loading | PARTIALLY COMPLETE | Parser and hosted path tested with fake credentials. Actual .env not opened during this audit; real key validity/API access deliberately not tested. |
| 8 | Credential protection | VERIFIED COMPLETE | `git check-ignore -v` resolves to nested .gitignore; `git ls-files course_project/.env` returns no tracked file. Key appears only in Authorization header; no key printing in source. Exceptions are reduced to type names. This is local/static evidence, not an audit of all historical commits. |
| 9 | Separate prompts | VERIFIED COMPLETE | `prompt(..., draft=None)` generates baseline instructions; verification includes the saved draft and restricted JSON decision instructions. Question fields explicitly allowlisted. |
| 10 | Exact reuse | VERIFIED COMPLETE | Paired tests check identical evidence and draft; runner saves baseline before verifier, with no retrieval inside run_pair. |
| 11 | Timings/tokens | PARTIALLY COMPLETE | Success paths tested for HTTP vs whole-call time and A/B logical totals; missing usage stays null. Failed/interrupted requests lack verified provider usage; truncated response usage may be retained only in ledger. No actual remote measurements yet. |
| 12 | $2 tracking | VERIFIED COMPLETE | Persistent reservations, usage settlement, failed/unknown reservations retained, preflight check and exclusive run lock tested. Estimates apply only to this program, not a provider-side/account-wide cap. No real spending ledger exists yet. |
| 13 | Dry run | VERIFIED COMPLETE | CLI executed on real AMD data: 286 passages, three questions, no inference. Dry-run path never loads API key. |
| 14 | Local tests | VERIFIED COMPLETE | Ten course tests and six extraction tests passed; fake six-call orchestration uses a temporary ledger and no network. |
| 15 | Documentation alignment | VERIFIED COMPLETE | README and plan corrected for current adapter/test status; request-only timing added and limitations documented. Earlier log decisions preserved. |
| 16 | Literature/paper | PARTIALLY COMPLETE | `paper_outline.md` contains verified reference starting points and word budget. Final literature synthesis, paper, actual results and peer-review materials remain unfinished. |
| 17 | Personal project preserved | VERIFIED COMPLETE | No changes outside course_project during checkpoint; original roadmap and shared implementation preserved. Existing uncommitted course changes preserved; no commit/push performed. |

## Differences and limitations

- The claimed nested .env ignore rule matches the current repository. No conflict with approved model, scope or budget was found.
- “Implemented” does not mean live-tested. Provider account/key access remains unverified and six calls are planned, not performed; baseline failures can reduce the call count.
- API HTTP timing is now separate from call-handling time. Whole-workflow totals include local budget handling and retrieval; PDF preparation is separate.
- The test runner's printed spending amount comes solely from fake responses in a temporary directory. No experiment JSONL or real spending ledger existed during inspection.
- The 8–12 hour estimate was the earlier total reduced-project estimate, not an estimate of work still remaining.
- Exact deadline, final rubric and whether literature/references/code count toward 500 words remain unknown. Source acquisition URLs/dates still require confirmation.

## Readiness and shortest path

Locally ready for an explicitly authorized first hosted execution, with account access necessarily unverified. No further architecture or provider decision is needed. Do not execute until the user authorizes both paid calls and transmission of the selected questions and report excerpts.

Then run `python -m course_project.pipeline run --allow-paid` from the repository root, retain every result/failure, manually score A/B using the frozen rubric, synthesize the literature, finish the <=500-word paper and explained code excerpt, and check the final submission/peer-review rubric. Do not regenerate answers merely to obtain improvements.
