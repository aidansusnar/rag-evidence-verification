# Reduced course project decision log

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
