# Reduced course project decision log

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
