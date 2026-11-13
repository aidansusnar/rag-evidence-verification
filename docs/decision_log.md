# Research decision log

## DL-003 · 2026-11-13 · Reusable raw PDF extraction with page provenance

| Field | Entry |
|---|---|
| **Decision** | Implement an isolated PDF-to-page function using existing PyMuPDF, raw text in source order, zero-based PDF indexes and separate embedded page labels. |
| **Context** | User authorized the next extraction task. Keep the approved two-report pilot; additional reports remain optional and repeated workloads must be labeled. |
| **Alternatives considered** | Reuse the gold-reading diagnostic as a runtime loader; combine extraction with normalization/chunking; silently skip failed pages. |
| **Evidence** | Six synthetic tests pass; both pilot PDFs extract with expected 121/503 page counts and metadata checks. Existing PyMuPDF 2.0 is pinned without installing dependencies. |
| **Remaining risks** | No OCR or financial-table reconstruction; embedded labels may not match visible printed numbers. Parser emits a local telemetry persistence warning. Dependency compatibility beyond the tested environment is unknown. |
| **Outcome** | Raw immutable page records include document ID, source filename/checksum and parser/version. Whole-document failure is explicit; normalization/chunking are next. No retrieval or inference implemented. |

## DL-002 · 2026-11-12 · Approve three experiments and modular research architecture

| Field | Entry |
|---|---|
| **Decision** | Adopt Systems A/B/C and three required experiments: cloud LLM inference/reliability, document-processing scalability, and end-to-end performance; preserve simple modular Python boundaries. |
| **Context** | User-approved master task expands the original A/B-only plan. This supersedes that scope restriction, while preserving DL-001's research topic and existing scoring rubrics. |
| **Alternatives considered** | Retain A/B-only scope; require a production deployment or distributed cloud cluster. Neither matches the approved deliverable. |
| **Evidence** | Explicit user approval in the November 12 documentation-integration task; no performance results are implied. |
| **Remaining risks** | Time/budget, unknown assignment details, sufficiency policy, workload design, environment compatibility and pilot overlap remain to be finalized. |
| **Outcome** | Documentation integrated; all three systems and experiment runners remain unimplemented. A/B share exact evidence and draft; C permits one corrective retrieval; local Spark is not multi-machine cloud deployment. |

## Decision log

Newest decisions first. DL-00X is the template identifier, not an assigned decision. The blank table below is retained as the original entry template.


## DL-001 · 2026-10-29 · Research topic selection

| Field | Entry |
|---|---|
| **Decision** | Investigate evidence verification in financial RAG. |
| **Context** | The project requires a manageable research topic connected to Cloud Computing. |
| **Alternatives considered** | A general RAG demonstration without verification. |
| **Evidence** | FinanceBench provides reference answers and supporting financial evidence suitable for a controlled comparison. |
| **Remaining risks** | Small evaluation sample and implementation time constraints. |
| **Outcome** | *(pending)* |
---

| Field | Entry |
|---|---|
| **Decision** | |
| **Context** | |
| **Alternatives considered** | |
| **Evidence** | |
| **Remaining risks** | |
| **Outcome** | *(pending)* |
