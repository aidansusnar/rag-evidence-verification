# DSCI-D 416 FinanceBench experiment

The completed course experiment compares standard and evidence-verified RAG on three FinanceBench questions about AMD’s FY2022 Form 10-K. The [results summary](results_summary.md) gives the paired outcomes, both figures, and the frozen input checksums.

## Reproduce the recorded results offline

From the repository root, run:

```bash
python -B course_project/scripts/reproduce_results.py
```

The [script](scripts/reproduce_results.py) needs only Python 3’s standard library and the adjacent [recorded metrics](scripts/recorded_metrics.json). The input contains selected measurements and rubric v0.1 scores from run `20261129T234510795704Z`. The script summarizes the saved scores and recalculates mean latency, token totals, and estimated cost. The [captured output](scripts/reproduce_results_output.txt) includes the verifier’s JSON parsing failure.

The demo uses recorded values and runs without credentials, the filing, or the benchmark. To execute PDF extraction, passage retrieval, or the offline tests, follow the [root setup](../README.md#run-locally).

## Original hosted pipeline

[`pipeline.py`](pipeline.py) uses the shared [PDF extractor](../src/extraction.py) and local TF-IDF retrieval. It saves each baseline before sending the exact draft and the same ordered passages in one verification request. [`openai_client.py`](openai_client.py) records HTTPS request latency, usage, failures, and estimated cost. [`tests/`](tests/) checks pairing, verifier parsing, and request handling with fake transports.

The scored run used OpenAI’s `gpt-4.1-mini`. The [hosted runner instructions](../README.md#historical-hosted-inference) describe the inputs and access needed for a fresh paid run. The [course rubric](implementation_plan.md#manual-rubric-v01) and [scoring provenance](decision_log.md#cp-008--2026-11-29--record-completed-student-review) describe how the saved outputs were evaluated.
