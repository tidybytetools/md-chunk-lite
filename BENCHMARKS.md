# Benchmarks for md-chunk-lite

These numbers come from our benchmark run of 2026-12-21 17:01 UTC. Every number is taken from results/results.json. Charts and the full comparison: https://tidybytetools.com/benchmarks/

- md-chunk-lite breaks 0 table pieces and 0 code pieces, and 0.0% of its chunks go over 512 tokens. LangChain breaks 20 table pieces and 10 code pieces.

![chunk-quality](benchmarks/chunk-quality.png)

## Where we lose

- Nothing in this run.

## How it was tested

- Every test file is made by a script, so the right answer is known. Each tool runs with its default settings.
- Cold start is the median of 3 fresh runs. Peak memory is the most memory the process used.
- The plain-AI (LLM) baseline was not run (no LLM API key in the environment).
- Setup: Python 3.12, pinned packages, rerun every Monday by GitHub Actions.
