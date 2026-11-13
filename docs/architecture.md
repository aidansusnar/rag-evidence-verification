# Research application architecture

Approved design, November 12, 2026. Reusable extraction now exists in `src/extraction.py` (November 13); the remaining interfaces below are planned Python boundaries. See [scope](project_scope.md), [protocol](evaluation_protocol.md), and [status](current_status.md).

## Components and interfaces

Use simple functions and serializable records before introducing classes or frameworks. The initial interface may be a CLI; no CLI currently exists.

| Boundary | Input → output | Responsibility |
|---|---|---|
| Ingestion/provenance | Local files + manifest → source records | IDs, origin, checksums, document versions and permissions |
| Extraction | Source record → page records | PDF text, document ID, zero-based PDF page index, optional printed label, parser/version and errors |
| Normalization/chunking | Pages + settings → chunk records | Deterministic text/boundaries, page spans, chunk IDs and source hashes; preserve financial figures |
| Embedding/index | Chunks + model revision → vectors/index manifest | Stable chunk/vector mapping, model/configuration provenance |
| Retrieval | Question + permitted document ID + settings → ordered evidence | Document filtering, chunk IDs, text, scores and context budget |
| Hosted inference | Explicit runtime prompt + settings → response/usage | Provider adapter, request timing, token usage, errors and bounded retry policy |
| Verification | Question + ordered evidence + draft → final answer/decision | One pass; accept, revise within pass, or abstain; no retrieval or gold labels |
| Adaptive retrieval | Question + initial evidence → final evidence/decision | Sufficiency assessment and at most one correction; policy frozen before evaluation |
| Orchestration | Frozen run configuration + runtime questions → run records | Shared A/B draft, C trace, sequential work ordering and failure preservation |
| Metrics/storage | Stage events + outputs → structured local records | JSONL-style appendable records and run manifest; exact serialization format to finalize; secrets excluded |
| Evaluation | Completed records + isolated gold labels → scores/notes | Independent correctness, supplied-evidence support and abstention scoring |
| Configuration/logging/testing | Versioned settings and fixtures → reproducible behavior | Validation, provenance, sanitized logs, meaningful metadata/control/leakage tests |

Keep reusable extraction/normalization/chunking identical across sequential, parallel and local Spark adapters. Embeddings stay outside the initial processing benchmark. Do not couple evaluation labels to runtime question records. The existing diagnostic accesses gold labels for inspection and must not become a runtime loader.

## Implemented extraction interface

`extract_pdf(path, *, document_id) -> list[PageRecord]` reads source bytes once and extracts raw text with `get_text("text", sort=False)`. Records preserve the caller-supplied stable document ID, source filename (no absolute path), SHA-256, zero-based page index, embedded label (empty if absent), text and parser/version. Labels are PDF metadata, not inferred printed page numbers. Empty text is retained; OCR and table reconstruction are not performed.

Missing/unreadable files raise standard filesystem errors. Corrupt/encrypted PDFs or extraction failures raise `PDFExtractionError`; partial documents are never returned. Files close on success or failure. Synthetic tests cover these behaviors; both pilot PDFs were extracted with metadata checks. Normalization and chunking remain separate planned stages.

## Data flow and experimental controls

```mermaid
flowchart TD
    D[Local reports and provenance] --> P[Extract / normalize / chunk]
    P --> I[Embed / index]
    Q[Question and permitted source ID only] --> R[Initial retrieval]
    I --> R
    R --> G[A: generate initial draft]
    G --> A[A output and immutable evidence/draft record]
    A --> V[B: one verification pass]
    V --> B[B: accept / revise within pass / abstain]
    R --> S[C: sufficiency assessment]
    S --> F[Sufficient: retain initial evidence]
    S --> C[Insufficient: at most one corrective retrieval]
    I --> C
    C --> F
    F --> CG[C: generate from final evidence]
    CG --> CV[C: same verification policy]
    A --> M[Structured run records and metrics]
    B --> M
    CV --> M
    M --> E[Offline evaluation and experiments 1 / 3]
    L[Isolated benchmark labels] --> E
    P --> X[Experiment 2: equivalent sequential / parallel / local Spark processing]
```

C's initial retrieval can reuse a compatible recorded result for efficiency, but this is not an A/B control requirement. Record whether reused and its logical cost; C's final evidence/draft may differ. B cannot independently retrieve or regenerate A's draft. C gets only one correction and the same one-pass verification policy. B/C changes evidence as well as generation and cannot isolate verification.

Instrument local stages and each hosted request separately. A/B logical totals include shared work, while actual billing counts it once. Experiments 1 and 3 use the same records. Offline ingestion/index construction is separate from online query timing, with cold initialization disclosed.

## Diagram placeholder

Expected asset: `docs/architecture/financial-rag-system.png`. It is absent as of this audit; no image was created. README references this placeholder and this Mermaid description. If supplied later, verify that it shows exact A/B reuse, bounded C correction, gold isolation, and the distinction between local Spark and cloud inference. Do not silently alter a supplied image.

## Extension boundaries

Additional financial/nonfinancial datasets and alternative parsers map to source/page records; chunking, hybrid retrieval, reranking and alternative embeddings map to chunk/evidence interfaces. Hosted or local models map to inference responses and usage records. Structured extraction/validation, model-behavior studies and other ML workflows can consume versioned records independently. Larger processing, cloud deployment, external pipelines and orchestration can replace execution adapters while preserving provenance and evaluation isolation. These are optional after-course extensions; no plugin framework, API server or production infrastructure is required now.
