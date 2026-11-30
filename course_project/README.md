# FinanceBench course implementation

- [`pipeline.py`](pipeline.py) extracts and ranks passages, checkpoints the baseline, and validates the verifier response.
- [`openai_client.py`](openai_client.py) sends requests to OpenAI Chat Completions and records latency, usage, failures, and budget estimates.
- [`tests/`](tests/) covers deterministic retrieval, evidence and draft reuse, verifier validation, and request handling with fake transports.

The shared PDF extractor is in [`src/extraction.py`](../src/extraction.py). Start with the [root README](../README.md) for setup and tests, then see the [sanitized results summary](results_summary.md) for the frozen inputs and measured outcomes.
