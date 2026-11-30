# FinanceBench experiment results

The scored run on November 29, 2026 used three FinanceBench questions from AMD’s FY2022 Form 10-K. Each question received one baseline request and one verifier request. Both used `gpt-4.1-mini`, which returned the snapshot `gpt-4.1-mini-2025-04-14`. Requests used temperature 0, a 600-token completion cap, a 60-second transport timeout, and zero automatic retries. The verifier received the exact saved baseline and the same ordered passages.

## Paired outcomes

| FinanceBench ID | Baseline | Verified | A API (s) | Extra verifier API (s) | B workflow (s) | A input / output tokens | Extra verifier input / output tokens |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| `financebench_id_00222` | Justified abstention | ACCEPT preserved the abstention | 4.051 | 3.716 | 7.783 | 1,460 / 213 | 1,768 / 240 |
| `financebench_id_00563` | Correct and fully supported | ACCEPT preserved the answer | 2.454 | 4.392 | 6.861 | 1,570 / 220 | 1,897 / 259 |
| `financebench_id_00757` | Justified abstention | JSON-format failure | 2.054 | 1.806 | 3.875 | 1,915 / 118 | 2,122 / 143 |

Both conditions answered 1/3 questions correctly. Their single substantive answer earned 2/2 for support in each condition. A had two abstentions. B had one abstention and one operational failure. The third verifier request returned HTTP 200, but Markdown fences around the JSON caused a parser error. Its time and tokens are included.

| Stage | Mean API latency (s) | Input tokens | Output tokens | Total tokens | Estimated cost (USD) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Baseline | 2.852881 | 4,945 | 551 | 5,496 | 0.0028596 |
| Additional verification | 3.304272 | 5,787 | 642 | 6,429 | 0.0033420 |
| Six-request total | — | 10,732 | 1,193 | 11,925 | 0.0062016 |

Mean B workflow latency was **6.172976 s** per question. It sums retrieval and the measured baseline and verifier calls. It excludes one-time PDF processing, the separate baseline checkpoint, verifier parsing, and final record persistence. API latency covers the HTTP request and response read. Cost estimates use reported token usage at the configured rates of $0.40 per million input tokens and $1.60 per million output tokens.

## Figures

- [API latency by question](figures/api_latency.png) stacks baseline and additional verification API time. Each bar uses HTTP request latency only.
- [Token usage by question](figures/token_usage.png) stacks baseline and additional verification input plus output tokens.

Both figures mark the third verifier request, which returned HTTP 200 before the response failed JSON parsing.

From the repository root, install the optional plotting dependency and regenerate the figures:

```bash
python -m pip install -r course_project/scripts/requirements-figures.txt
python -B course_project/scripts/generate_graphs.py
```

The generator writes PNG and SVG files to `course_project/figures/`. It uses the saved run when available and the published measurements in a public checkout. It runs offline.

## Frozen inputs and retrieval

The three questions were the first three exact matches for `AMD_2022_10K` in ascending FinanceBench ID order. PyMuPDF 2.0 extracted 121 pages and yielded 286 passages after chunking. The retriever uses page-bounded 300-word windows with 50-word overlap and selects the top three positive TF-IDF cosine scores. Ties break by zero-based PDF page index and word offset.

Ordered passages are shown as **PDF index / word offset / passage ID**.

| Question ID suffix | Rank 1 | Rank 2 | Rank 3 |
| --- | --- | --- | --- |
| `00222` | `91/250/a276633ea6540e6f86c18d21` | `3/250/1629549da3d304e7bcd9689c` | `64/0/d76156e484d95f7c370310ca` |
| `00563` | `42/250/66a8e4f513c6c560dd77d1c0` | `8/500/c3effe127ac4b42d52d8b0fd` | `8/250/b3d878bffaf36cc0d3baec74` |
| `00757` | `8/0/d724b50aee5eaf8406b6ea5b` | `101/250/a91d8fb83de07c8b833b70a5` | `10/0/e558fd426436592aaca3d479` |

### Input checksums

| Local path | SHA-256 |
| --- | --- |
| `data/financebench_open_source.jsonl` | `048ad864ba081f3b2a08df8bb9bbf30f4734a01c43970e2ba2a38a90742992da` |
| `data/pdfs/AMD_2022_10K.pdf` | `a3bd74088fae0ad4aa03d04998a1f4c64fd0b3c693841601b0ac49b46cf5c1f4` |

The scored run used uncommitted changes based on Git commit `7eb579904be8f30ade9abd7394a76c4e69f173a6`. The course code and tests in this repository match the audited reconstruction. The run did not capture byte-for-byte source at dispatch. The [offline setup](../README.md#run-locally) reproduces question selection and retrieval. Hosted responses and latency can vary on a fresh run.
