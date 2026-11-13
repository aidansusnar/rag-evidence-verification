# Repository audit — November 12, 2026

## A. Executive summary

The repository was a clean, documentation-led A/B research skeleton on `main` at `cb38732`. Its strongest existing assets were the experimental controls, separate correctness/support rubrics, abstention definitions, privacy rules and explicit lack of RAG results. The only executable functionality is a manual extraction diagnostic. Documentation now integrates the approved A/B/C architecture and all three experiments without implementing them or changing the original quality rubrics.

Ready for documentation review and a small extraction implementation task; not ready for experimental evaluation. No performance or reliability results exist. No dependencies were installed, paid APIs called, datasets downloaded/uploaded, files deleted, or commits/pushes made.

## B. Repository inventory

| Existing path | Purpose and audited status |
|---|---|
| `README.md` | Research overview; previously A/B-only, now includes approved expansion and accurate status |
| `AGENTS.md` | Privacy, Git, research and coding constraints; extended for C and three experiments |
| `docs/project_scope.md` | Scope, hypotheses, dataset, historical manual validation; expanded course deliverables |
| `docs/experiment_plan.md` | Original development roadmap; retained and supplemented with current dependency milestones |
| `docs/evaluation_protocol.md` | Valid original quality scoring and A/B controls; extended measurement procedures |
| `docs/decision_log.md` | One assigned historical decision (DL-001), template heading and blank template; DL-002 added |
| `requirements.txt`, `.env.example` | Zero-byte placeholders, not a configured environment |
| `.gitignore` | Broad Python rules plus local data, credentials and result exclusions; unchanged |
| `src/__init__.py` | Empty package marker; no application implementation |
| `tests/test_extraction.py` | 92-line local inspection script; executed successfully; no assertions |
| `results/.gitkeep` | Only result artifact; no recorded experiment results |
| `data/` (ignored local inputs) | Benchmark JSONL and two PDF inputs accessible to diagnostic; contents unchanged and not published |
| Architecture assets | No existing diagram found; requested PNG absent; text/Mermaid placeholder added |

No additional tracked application modules, architecture images or project documentation existed. Initial tracked-file list contained 12 files. Branch inventory: `main`, local refs `origin/main`, `origin/HEAD`; remote state not refreshed. Recent commits: `cb38732`, `300217e`, `5c884a4`, `0cded00`, `8aa5b69`. Initial working tree was clean, so no unrelated edits needed preservation.

Implemented and verified: script execution, benchmark loading, exact document counts, first-page extraction and mixed normalized evidence-match observations. Partially implemented: dataset feasibility preparation. Implemented but not assertion-tested: diagnostic logic and edge cases. Documented but unimplemented: all RAG/scalability/evaluation pipelines. Missing: frozen manifest/configuration, dependency versions, executable runners, architecture PNG and measured results. Historical quick-ratio reproduction, permission approval, course requirements and cloud deployment cannot be independently established from source alone.

## C. Findings before changes

References in this section are line numbers in the **pre-change HEAD `cb38732`**, so they remain independently inspectable with `git show cb38732:<path>`.

| Finding | Evidence and disposition |
|---|---|
| Old title and narrow objective | `README.md:1`, `docs/project_scope.md:2`, `docs/experiment_plan.md:2`, `docs/evaluation_protocol.md:3`; updated title and added broader questions without dropping A/B motivation |
| A/B-only architecture and evaluation | `README.md:15`, `docs/project_scope.md:83`, `docs/experiment_plan.md:16`, `docs/evaluation_protocol.md:33`; no C or required scalability/end-to-end procedures; added bounded C and three experiment tracks |
| Strong existing controls worth preserving | `docs/evaluation_protocol.md:57` and `:68`: exact ordered evidence and one shared initial answer; preserved |
| Revision policy more precise than general roadmap | `docs/evaluation_protocol.md:55` specifies revision within one verification pass; preserved and clarified across handoff/architecture |
| Valid separate scoring and abstention definitions | `docs/evaluation_protocol.md:82`, `:137`, `:179`; unchanged, extended to C; added operational failed-abstention rate and failure accounting with rationale |
| Spark restriction needed explicit supersession | `docs/project_scope.md:164`, `AGENTS.md:99`; previously conditional inclusion; approved processing benchmark now supplies the technical justification, without claiming cloud deployment |
| Minimum deliverable and effort estimate incomplete for new scope | `docs/project_scope.md:333`, `docs/experiment_plan.md:245`, `:341`; original A/B milestones preserved and explicitly subordinate to new three-experiment completion criteria; effort estimate marked stale |
| Environment cannot provision pipeline | `requirements.txt` and `.env.example` empty (no line numbers exist); no invented installation/configuration commands added |
| Diagnostic is not an automated regression suite | `tests/test_extraction.py:10` reads benchmark rows; `:70` prints reference answer; no assertions; never reuse as runtime loader |
| Historical validation insufficient as reproducible result | `README.md:32`, `docs/project_scope.md:266`; manual calculation lacks stored procedure/results; labeled historical rather than rerun |
| Decision-log template ambiguity | `docs/decision_log.md:1`, `:16`; placeholder heading and blank table retained/labeled; DL-001 preserved, newest DL-002 dated actual current date |
| Missing handoff/provenance/interface detail | Tracked-file inventory had no CLAUDE/status/architecture/reproducibility documents; essential distinct documents added |
| No image to validate | `docs/architecture/financial-rag-system.png` absent; no image fabricated or silently edited |

No conflicting A/B system definitions, broken existing relative Markdown links, or duplicate substantive sections were found. Repeated scope/plan/protocol summaries serve different purposes; new details link to canonical documents. No credentials appeared in inspected tracked files; private environment files were not read.

## D. Changes made

| Modified/created path | Change, rationale and approved requirement |
|---|---|
| `README.md` | Current title, verified diagnostic context, A/B/C, all experiments, accurate stack/status, navigation and diagram placeholder; user-facing source of truth |
| `docs/project_scope.md` | Broader questions, three required deliverables, bounded C, cloud relevance and optional extension boundary; preserves original hypotheses/manual validation |
| `docs/experiment_plan.md` | Dependencies, artifacts, completion criteria, risks and next task for all experiments; marks old timeline as requiring re-estimation |
| `docs/evaluation_protocol.md` | C rules, measurement units, hosted/request accounting, equivalent processing benchmark, end-to-end traces, failure handling and provenance; preserves existing quality rubrics |
| `docs/decision_log.md` | Adds current-date DL-002 in established table format, explains superseded A/B-only scope, preserves DL-001 and template |
| `AGENTS.md` | Authoritative reading list, C/control/leakage rules, modular boundaries, relevant checks, status accuracy and protection of unrelated changes |
| `docs/current_status.md` (new) | Observed branch/milestone, executed diagnostic, missing work, open decisions and next task; avoids confusing plans with code |
| `docs/architecture.md` (new) | Simple planned interfaces/data flow, complementary Mermaid and PNG placeholder; limits future extensibility to independent optional adapters |
| `docs/reproducibility.md` (new) | Real preparation commands, missing provenance/environment/configuration, freeze and storage requirements; no fictional runner commands |
| `CLAUDE.md` (new) | Concise assistant entry point linking canonical documentation instead of copying it |
| `docs/repository_audit.md` (new) | This requested report, inventory, evidence, validation and priorities |

Existing prose was edited selectively and augmented; original research decisions, rubrics and development milestones were retained. Metadata trailing spaces were normalized for clean diff validation.

## E. Three-experiment coverage matrix

| Experiment | Scope | Implementation plan | Evaluation specification | Readiness |
|---|---|---|---|---|
| 1 — Cloud inference/reliability | `project_scope.md` §16; README | `experiment_plan.md` §14 phases 3, 4, 6 | `evaluation_protocol.md` §§3–5, 13.1–13.2, 13.5 | Sufficient design boundaries; model/prompts/budget/configuration still to freeze; unimplemented |
| 2 — Processing scalability | `project_scope.md` §16; README | `experiment_plan.md` §14 phases 1, 5 | `evaluation_protocol.md` §13.3 | Equivalent operations, workload selection, timing and metrics specified; workload sizes/environment/repetitions proposed, not finalized; unimplemented |
| 3 — End-to-end performance | `project_scope.md` §16; README | `experiment_plan.md` §14 phase 6 | `evaluation_protocol.md` §§13.4–13.5 | Full trace/throughput/failure boundaries specified; exact timeout/retry policy still open; unimplemented |

## F. Research methodology review

A/B remains a controlled paired comparison with exactly one generation and identical ordered context. C can change evidence/draft; B/C is a broader architecture comparison. Gold labels stay outside generation, retrieval/sufficiency and verification. Correctness, support and abstention categories are unchanged; the supplement explicitly operationalizes failed-abstention rates and handling of missing outputs.

Decisions requiring review/finalization: five development IDs and overlap with the 12, exact evaluation IDs/provenance, model/provider/settings/budget, embedding/chunk/top-k parameters, sufficiency criterion, corrective query/context merge policy, prompt versions, evaluator/rounding judgments, retry/timeout limits, pricing snapshot, processing workloads/repetitions/hardware and assignment requirements. The one-call verifier is already established; separate revision is not an unresolved default. No approval is needed to reapprove the three experiments themselves.

## G. Cloud computing review

The approved design meaningfully studies remote inference consumption and billing, network/API wait, parallel document processing, startup/scheduling overhead, throughput, scaling and reliability-versus-compute tradeoffs. This is more concrete than the original conceptual Hadoop/MapReduce connection. Local PySpark tests local parallelism only; it neither proves distributed scaling nor represents multi-machine cloud deployment. Hosted inference is planned, not yet demonstrated. No cloud infrastructure or Hadoop is necessary for the initial deliverable.

## H. Claude handoff readiness

Another assistant can now identify the project, rationale, scope, systems, experiments, controls, datasets, implemented/planned work, decisions, environment limits, next task, records and extension boundaries from repository files. It can continue isolated processing work after documentation review and parser/page convention confirmation. It cannot independently invent missing assignment details, provenance permissions, budget or frozen model/policy choices. CLAUDE.md links to the authoritative documents and current status, with no need for prior chats.

## I. Prioritized remaining tasks

- **P0 — Before relevant implementation:** Review assignment and actual deadline; confirm source/provenance and development/evaluation split; confirm extraction/page conventions. Before hosted/adaptive implementation, finalize provider/model/budget and sufficiency/correction policy. Choose dependency/runtime versions only when needed; substantial changes follow AGENTS.md.
- **P1 — Before experimental evaluation:** Implement modular processing with meaningful tests; retrieval/indexing; exact shared A/B records; bounded C; usage/timing/error storage; sequential/parallel/local Spark equivalents and output validation. Freeze prompts/configuration/workloads/prices/retry rules; independently score all questions, then analyze the same records for Experiments 1 and 3.
- **P2 — Optional:** Approximately 20 questions, genuine additional reports, concurrency tests, actual cloud deployment, hybrid retrieval/reranking, alternative models/parsers and other post-course extensions. No production infrastructure or fine-tuning required.

## J. Git diff summary and validation

Changed existing files: `README.md`, `AGENTS.md`, `docs/project_scope.md`, `docs/experiment_plan.md`, `docs/evaluation_protocol.md`, `docs/decision_log.md`.

Created: `CLAUDE.md`, `docs/current_status.md`, `docs/architecture.md`, `docs/reproducibility.md`, `docs/repository_audit.md`.

Validation: inspected tracked diff and all new documents; `git diff --check` passed. Relative Markdown links and heading anchors validated; no duplicate headings. Checked all experiment tracks, A/B reuse, C bound, scoring preservation and local/cloud terminology. `python tests/test_extraction.py` exited 0; sanitized summary retained only counts/matches, not benchmark answers. PyMuPDF stderr was nonempty; no warning-free claim is made. No paid API or application experiment ran.

Protected files (`src/`, `tests/`, `requirements.txt`, `.env.example`, `.gitignore`, `results/`) have no diff. Data files were read only through the existing diagnostic; no dataset mutation was performed. No credentials or private machine paths were added to documentation; no environment secrets were read. HEAD remained `cb38732`; no commit, push, dependency installation, dataset download/upload or deletion occurred.

## K. Recommended next step

Review this documentation, then implement the smallest reusable PDF-to-page extractor with stable document/page metadata and tests for empty pages and extraction errors. Keep normalization/chunking separate, and do not introduce benchmark gold labels or hosted inference into this first module.
