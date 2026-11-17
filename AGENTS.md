
# AGENTS.md — RAG Evidence Verification

> **Current course deliverable:** Work under [`course_project/`](course_project/README.md) follows its separately authorized three-question A/B scope and local instructions. The larger research roadmap below is preserved for future work; do not apply its A/B/C or scalability deliverables to the course folder.

## Project Overview

This repository contains an individual Cloud Computing research project investigating whether evidence verification improves the reliability of Retrieval-Augmented Generation (RAG) on financial questions.

The approved course scope compares Systems A (standard), B (evidence-verified), and C (adaptive) using FinanceBench across three experiments: cloud inference/reliability, document-processing scalability, and end-to-end performance.

Read the following documents before making significant changes:

- `README.md`
- `docs/project_scope.md`
- `docs/experiment_plan.md`
- `docs/decision_log.md`
- `docs/evaluation_protocol.md`
- `docs/current_status.md`
- `docs/architecture.md`
- `docs/reproducibility.md`

## 1. Privacy and Sensitive Information

- Do not expose, print, commit, or publish API keys, access tokens, passwords, or other credentials.
- Do not include personal email addresses, phone numbers, private account information, or unrelated personal details in generated documentation, logs, or code.
- Do not copy local environment variables or `.env` contents into responses, commits, or generated files.
- Do not upload local datasets, financial PDFs, or repository contents to external services without explicit authorization.
- Treat files under `data/` as local research materials. Do not commit them unless redistribution permissions have been reviewed and explicit approval has been given.
- Do not include private filesystem paths or machine-specific usernames in public-facing documentation.
- If sensitive information is discovered, report the issue without reproducing the sensitive value.

## 2. Repository and Git Safety

- Respect `.gitignore`.
- Do not modify Git history, force-push, or delete files without explicit authorization.
- Do not automatically commit or push changes unless explicitly requested.
- Do not add unnecessary dependencies.
- Keep generated experiment outputs separate from source code.
- Prefer small, reviewable changes.
- Inspect Git status first and preserve unrelated user edits.

## 3. Research Integrity

- Never fabricate experimental results, evaluation scores, citations, or benchmark outcomes.
- Clearly distinguish implemented features from proposed features.
- Do not claim that a system has been tested unless tests were actually executed.
- Preserve benchmark reference answers for evaluation only.
- Do not expose gold answers or annotated gold evidence to generation, retrieval-sufficiency, corrective retrieval or verification prompts. Keep runtime records separate from evaluation labels.
- Keep baseline and verified RAG comparisons consistent.
- Report failures and limitations accurately.

## 4. Experimental Controls

The baseline and verified configurations should use:

- The same benchmark questions.
- The same source documents.
- The same retrieved passages.
- The same initial generated answers.
- Consistent model settings.

The verified configuration may add verification and at most one revision attempt, subject to the finalized experimental design.

System C may retrieve different evidence, with at most one corrective retrieval, then generation and the established verification policy. B/C compares architectures, not the isolated verification effect.

The current protocol permits one verifier pass, with revision inside that pass; a separate revision call requires a documented protocol change. Record stage timings, request attempts, tokens, costs and failures. Reuse Experiment 1 records for Experiment 3; do not duplicate hosted calls. Validate equivalent processing outputs for Experiment 2; local PySpark is not a cloud cluster.

## 5. Coding Conventions

- Use Python for the implementation.
- Prefer simple, readable, modular code.
- Preserve source document and page metadata.
- Use reproducible configuration settings.
- Keep API credentials outside source code.
- Add tests for important processing and evaluation functions.
- Avoid unnecessary frameworks or infrastructure.
- Document dependencies in `requirements.txt`.
- Preserve simple boundaries between processing, retrieval, inference, evaluation and run storage as described in `docs/architecture.md`.
- Run relevant available tests before reporting completion; distinguish diagnostics from assertion-based tests and report unavailable checks.

## 6. Documentation

- Update documentation when implementation decisions materially change.
- Record significant research and architecture decisions in `docs/decision_log.md`.
- Use the decision log format established in that file.
- Keep the newest decisions at the top.
- Preserve earlier decisions when superseded.
- Do not mark proposed features as completed.

## 7. Before Making Major Changes

Before introducing a new dependency, changing the retrieval architecture, modifying evaluation criteria, or expanding project scope:

1. Review the relevant project documentation.
2. Explain the proposed change and its rationale.
3. Identify potential effects on reproducibility and evaluation.
4. Request approval before making substantial architectural changes.

## 8. Scope Boundaries

Prioritize a small, reproducible experiment.

Do not introduce:

- Model fine-tuning.
- Complex autonomous agent frameworks.
- Production web infrastructure.
- Hadoop or Spark without a clear technical need.
- Unnecessary additional benchmarks.

The initial experiment uses 12 FinanceBench questions from AMD and PepsiCo 2022 Form 10-K reports. Local PySpark has a defined role in the required scalability experiment. Future extension points are optional, not current deliverables. Keep implementation status tied to code and executed checks.

## 9. Communication

- Explain significant changes clearly.
- Identify assumptions and unresolved questions.
- Do not silently modify experimental methodology.
- Prefer correctness, reproducibility, and transparency over unnecessary complexity.
