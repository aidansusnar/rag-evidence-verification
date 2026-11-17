# Claude entry point

> **Current course deliverable:** Work under [`course_project/`](course_project/README.md) follows its separately authorized three-question A/B scope and local instructions. The larger research roadmap below is preserved for future work; do not apply its A/B/C or scalability deliverables to the course folder.

Read [AGENTS.md](AGENTS.md) first, then [README](README.md), [scope](docs/project_scope.md), [plan](docs/experiment_plan.md), [protocol](docs/evaluation_protocol.md), [decisions](docs/decision_log.md), [current status](docs/current_status.md), [architecture](docs/architecture.md), and [reproducibility](docs/reproducibility.md).

This is a small Cloud Computing research application with three required experiments, not a production service. A/B reuse exact retrieved evidence and the same initial draft; C permits at most one corrective retrieval and is a broader architectural comparison. The verifier makes one pass, with revision inside that call. Keep gold answers/annotations out of all runtime prompts, including sufficiency assessments.

Reusable PDF extraction and synthetic tests exist alongside the historical manual diagnostic; normalization/chunking and all RAG systems remain planned. Consult current status for executed checks, open decisions and the next small task. Do not infer implementation from planned architecture, historical checkmarks or empty placeholders. Preserve unrelated edits, avoid unnecessary dependencies, log meaningful decisions and run relevant checks before reporting completion. Future extension points are optional; substantial changes still follow AGENTS.md approval rules.
