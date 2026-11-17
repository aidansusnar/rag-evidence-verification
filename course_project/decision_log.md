# Reduced course project decision log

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
