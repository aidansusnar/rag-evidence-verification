# Reduced course project decision log

## CP-010 · 2026-12-15 · Prepare the public course submission

| Field | Entry |
|---|---|
| **Decision** | Use the public results summary and the three-file offline demo as the course submission entry points. Keep the broader research roadmap in its existing location. |
| **Rationale** | A clean checkout can reproduce the recorded calculations without credentials or access to private artifacts. Separate scope labels distinguish the completed AMD A/B experiment from the proposed A/B/C research. |
| **Evidence and outcome** | The public [results](results_summary.md) and [offline demo](README.md#reproduce-the-recorded-results-offline) identify scored run `20261129T234510795704Z`. Original inference and evaluation records remain local. |

## CP-009 · 2026-12-14 · Add an offline reproduction for the paper

| Field | Entry |
|---|---|
| **Decision** | Provide a standalone Python standard-library script and a compact input derived from scored run `20261129T234510795704Z`. Use the script and its console output for the paper's executable demonstration. |
| **Context** | The clarified rubric requires executable source and output. Git omits the private run, original evaluation, benchmark and filing. |
| **Alternatives considered** | The existing figure generator already runs from the published summary with Matplotlib. The standalone script adds workflow means, score counts and estimated cost with no third-party dependency. |
| **Evidence** | The input retains the original per-stage measurements and reviewed rubric outcomes. The console output reproduces the paired answer outcomes, two ACCEPT decisions, the HTTP 200 parsing failure, and the reported timing, usage and cost. |
| **Remaining risks** | The demonstration recalculates metrics from saved values. Reproducing retrieval requires the frozen inputs and parser, and a fresh hosted run can produce different outputs and timing. |
| **Outcome** | See [source](scripts/reproduce_results.py), [input](scripts/recorded_metrics.json) and [captured output](scripts/reproduce_results_output.txt). |

## CP-008 · 2026-11-29 · Record completed student review

| Field | Entry |
|---|---|
| **Decision** | Preserve the student’s rubric v0.1 judgments as a separate review record for run `20261129T234510795704Z`. Retain the initial Codex evaluation as the original scoring record. |
| **Context** | One student reviewer completed the three cases on November 29, 2026. The worksheet describes an interactive review with passage summaries and assistant guidance for some judgments, so blinding was incomplete. |
| **Alternatives considered** | Keep a separate corroborating record or combine the two assessments. Separate records preserve each reviewer’s judgments and the original application outcomes. |
| **Evidence** | The worksheet agrees with the initial evaluation on correctness, evidence support and answer type for all six A/B outputs. The quick-ratio abstention was justified and preserved by a valid ACCEPT. The segment-growth answer was correct and fully supported and preserved by a valid ACCEPT. The customer-concentration baseline appropriately abstained. The student judged the raw verifier’s apparent ACCEPT reasonable given the retrieved evidence. The fenced JSON still caused `JSONDecodeError`, leaving no parsed decision or final answer. |
| **Remaining risks** | One student reviewer, incomplete blinding, three questions from one filing and one hosted run limit the conclusions. The archived reconstruction matches the audited source, with the historical dirty-tree qualification from CP-007. |
| **Outcome** | The eligible score denominators, two valid ACCEPT decisions and one verifier-format failure remain as reported in CP-007. The worksheet was preserved byte for byte alongside the evaluation, and hashes and provenance were recorded separately in the ignored evaluation directory. The completed worksheet and preservation record are retained locally. |

## CP-007 · 2026-11-29 · Record hosted run, rubric scores and budget reconciliation

| Field | Entry |
|---|---|
| **Decision** | Use scored run `20261129T234510795704Z` and rubric v0.1 for the course analysis. Preserve the original results and report the fenced-JSON response as an operational failure. |
| **Context** | The user authorized transmission of the three selected AMD questions and passages to OpenAI under a $2 cumulative estimated ceiling. An initial attempt recorded three HTTP 401 baselines and three skipped verifiers. A separately authorized synthetic OK test returned HTTP 200, with 12 input and 1 output token. The user then authorized one rerun of up to six requests. |
| **Alternatives considered** | Reparse the fenced JSON for scoring or rerun the study. Keep the frozen parser’s outcome and include all three questions without changing or rerunning the experiment. |
| **Evidence** | The preflight passed 22 offline tests. The scored run `20261129T234510795704Z` returned six HTTP 200 responses. Two valid ACCEPT decisions preserved an appropriate abstention and a correct answer. The third verifier response failed JSON parsing. Each condition answered 1/3 questions correctly and had 1/1 fully supported substantive answers. The quick-ratio balance sheet and FY22 concentration disclosure were absent from their retrieved passages. Verification added mean API latency of 3.304272 s and 6,429 tokens to 5,496 baseline tokens. |
| **Remaining risks** | Initial v0.1 scoring was AI-assisted and awaits student review. The manifest recorded a dirty checkout. The matching source reconstruction and patch are preserved locally, while a historical run-time source snapshot is unavailable. Course requirements and provider invoice reconciliation remain unconfirmed. |
| **Outcome** | The scored-run usage-based cost estimate was $0.0062016. The $0.0177936 cumulative ledger also includes $0.0115856 retained from the HTTP 401 reservations and $0.0000064 estimated for the synthetic test. Preserve the run, evidence manifest, original evaluation and ledger. Use the separate worksheet for new judgments. [Public results summary](results_summary.md). The independent audit is retained locally. |

## CP-006 · 2026-11-29 · Harden verifier output and request records offline

| Field | Entry |
|---|---|
| **Decision** | Freeze verifier prompt `v2` with an exact ACCEPT echo, a substantive REVISE with distinct supplied passage IDs, and one fixed ABSTAIN notice. Record the request dispatch boundary and preserve known transport/usage metadata when stages fail. |
| **Context** | The November 29 repository audit found incomplete verifier validation, gaps in request failure records, and uneven evidence coverage across the three AMD questions. |
| **Alternatives considered** | Keep free-text abstentions and interpret them later, or separate verification and revision into different requests. The fixed notice supports consistent interpretation within the one-request verifier. |
| **Evidence** | Offline regression tests check the exact prepared manifest and nine ranked passage IDs and text digests, fake-transport pairing and persistence, gold-field exclusion, malformed verifier output, and failed or blocked request records. |
| **Remaining risks** | Passage membership can be validated locally. Correctness and evidence support still require manual scoring. A near-limit baseline may exceed the shared cap when echoed in JSON, and an interrupted dispatch can leave provider receipt and usage unknown. Live access and measurements remain unverified. |
| **Outcome** | The first experiment retains the same AMD questions, retrieval, settings, one saved baseline, and one optional verifier request per question. The course README records observed evidence coverage. Paid execution and transfer still require explicit approval. |

## CP-005 · 2026-11-17 · Record PySpark feasibility without approving integration

| Field | Entry |
|---|---|
| **Decision** | Retain the implemented Python retrieval and current course scope. Record local PySpark preprocessing/retrieval as a possible addition with caveats, awaiting explicit implementation approval. Recording this assessment does not authorize Spark integration or paid inference. |
| **Context** | The user explored a stronger hands-on coursework connection while preserving the three AMD questions, exact A/B evidence/draft reuse, gpt-4.1-mini, six planned calls and $2 ceiling. The user requested retaining the assessment in the repository. |
| **Alternatives considered** | Keep Spark optional (recommended given limited time); add Spark DataFrame tokenization, term frequencies and lexical ranking to the real pipeline while preserving Python as the reference. A separate unrelated Spark demonstration or larger scalability study would add scope without serving this comparison. |
| **Evidence** | Installed PySpark 4.2.0 and Java 17 detected. Initial sandbox check could not bind a localhost socket. Outside the sandbox, the default Python 3.9 worker failed; explicitly setting process-local PYSPARK_PYTHON to the application's Python 3.14 interpreter allowed a synthetic DataFrame group/count/order operation to pass. That single diagnostic observed about 1.991 seconds startup and 1.568 seconds first-job execution; these are not retrieval benchmarks or evidence of speedup. No research data or API was used. [Spark 4.2 requirements](https://spark.apache.org/docs/4.2.0/index.html) were consulted. |
| **Remaining risks** | No Spark retrieval is implemented, and equivalence/performance on the three questions is untested. Floating-point aggregation can affect near-tie ranking. The environment emitted a pandas compatibility warning; avoid pandas-dependent features unless separately checked. Spark adds setup and startup overhead. Local execution demonstrates Spark transformations, not Hadoop MapReduce, multi-node scalability or cloud infrastructure deployment. |
| **Outcome** | No code, dependency or global environment changes. If approved later, minimally add spark_retrieval.py and equivalence tests; connect it through pipeline.py; record dependency/environment instructions and update course documentation. Preserve Python tokenization, raw-TF/smoothed-IDF cosine scoring, top-three positive scores, page/word-offset tie-breaking, exact passage text and metadata. Require identical passage IDs and order for all three frozen questions before selecting Spark for inference; document discrepancies rather than silently changing evidence. Keep extraction/chunking in existing Python code, measure Spark startup separately, and preserve all existing decisions. |



## CP-004 · 2026-11-17 · Synchronization audit and request timing clarification

| Field | Entry |
|---|---|
| **Decision** | Preserve approved scope and existing code; add HTTP request timing separately from whole-call bookkeeping time and document the audit without live requests. |
| **Context** | User requested item-by-item alignment verification and only small necessary fixes. |
| **Alternatives considered** | Treat mocked execution as live validation; reopen actual credentials; redesign architecture. None is needed. |
| **Evidence** | Ten course tests and six shared extraction tests pass; AMD dry run gives 286 passages for the frozen three IDs. Ignore/untracked checks passed for .env without opening it. No real hosted-result file or spending ledger exists. |
| **Remaining risks** | Actual credentials, remote responses and failure-path usage remain unverified. Literature/paper, source provenance details and final instructor rubric remain outstanding. |
| **Outcome** | Added alignment_checkpoint.md, clarified README/plan and added api_latency_seconds to successful call records with assertions. All checkpoint modifications confined to course_project; no paid calls, installs, commits or pushes. |

## CP-003 · 2026-11-17 · OpenAI integration with an approval gate and cumulative budget

| Field | Entry |
|---|---|
| **Decision** | Integrate OpenAI gpt-4.1-mini for both conditions using standard-library HTTPS, temperature 0, 600-token output cap, 60-second timeout and no automatic retries. Load only OPENAI_API_KEY from the ignored local .env. |
| **Context** | User selected the model and a $2 maximum including tests/retries, explicitly withholding approval for paid calls. All changes confined to this folder. |
| **Alternatives considered** | Add SDK/dotenv dependencies; make live test requests; use an in-memory per-run budget. None is needed or authorized. |
| **Evidence** | Ten local tests passed with fake keys/mocked transport; real PDF dry run succeeded without key loading or requests. Official API/model documentation checked for request fields and pricing. |
| **Remaining risks** | No live access, provider response, or quality outcome validated. Byte-based reservations and token prices estimate this adapter's usage, not account-wide billing. Persist the ledger and recheck prices before future runs. |
| **Outcome** | Added adapter, durable cumulative reservations/settlement, exclusive experiment lock, explicit --allow-paid gate, baseline checkpoint before verification and hosted run command. Current six-call heuristic estimate $0.0075; deliberately loose preflight allowance $0.5764. No paid calls, installs, commits or uploads occurred. |

## CP-002 · 2026-11-17 · Implement local three-question preparation and retrieval

| Field | Entry |
|---|---|
| **Decision** | Fix AMD and the first three exact-document IDs in ascending order; implement 300-word page-bounded windows, 50-word overlap, top-three TF-IDF cosine ranking and provider-independent A/B call handling. |
| **Context** | User supplied a master implementation prompt authorizing safe local implementation while requiring provider selection before provider-specific integration. Exactly three questions supersede CP-001's optional five-question allowance. |
| **Alternatives considered** | Embeddings, larger samples, or selecting questions based on model outcomes; all excluded. |
| **Evidence** | Five synthetic tests passed. Local AMD dry run produced 286 passages and records for three questions with no API calls. Existing six extraction tests also passed. |
| **Remaining risks** | Hosted client and end-to-end hosted persistence are not implemented; provider/model/budget and transfer authorization remain pending. No quality scores exist; table fidelity and lexical relevance remain limitations. |
| **Outcome** | Shared extraction reused without modification; runtime questions contain no gold fields; generated files ignored and uniquely named. Added course-specific assistant guidance and concise parent entry-point links, preserving the larger roadmap. |


Newest decisions first. This log applies only to `course_project/`; the original research log and larger plan remain intact.

## CP-001 · 2026-11-17 · Separate a minimal A/B course deliverable

| Field | Entry |
|---|---|
| **Decision** | Create a separate course workspace for one report, three questions by default (five maximum), deterministic local retrieval, baseline generation and one verification pass, manual paired scoring, and a paper of at most 500 words. |
| **Context** | The user explicitly authorized reducing scope due to limited time and preserving the larger project for later. The supplied instructor page asks for a short paper, working code with explanations and a literature survey; it does not establish the student's three-experiment plan as a course requirement. |
| **Alternatives considered** | Complete the original A/B/C and scalability plan; rewrite the original research documents; duplicate code and datasets into an independent project. These add effort or obscure the preserved research work. |
| **Evidence** | User-supplied assignment text and explicit folder/scoping instructions on November 17. Existing repository documents and extraction interface were reviewed; no new empirical results are implied. |
| **Remaining risks** | Final rubric/deadline and word-count details unknown; provider/model, budget and external-transfer permission unresolved. Lexical retrieval and raw PDF tables may limit evidence quality. Tiny sample, prior question exposure, and single-reviewer scoring prevent general claims. |
| **Outcome** | Planning documents and local ignore rules created only. AMD, three questions, page-bounded windows and TF-IDF retrieval are proposed starting choices, not implemented or tested features. Original System C, Spark, scalability and expanded studies are deferred for this deliverable. Shared extractor/dependency record and existing local inputs remain outside this folder and are explicitly documented. No pipeline code, results, paid calls, uploads, dependency installations, commits or pushes. |
