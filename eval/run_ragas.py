"""Week-1 RAGAS baseline.

    python -m eval.run_ragas

Reads eval/testset.jsonl (aim for 30 questions), runs each question through
the graph, and scores faithfulness and context precision. Writes a dated
report to eval/reports/. The first run is the BASELINE: later weeks must
beat it on the same test set."""

from __future__ import annotations

import json
from pathlib import Path

TESTSET = Path(__file__).with_name("testset.jsonl")
REPORTS = Path(__file__).with_name("reports")


def load_testset() -> list[dict]:
    return [json.loads(line) for line in TESTSET.read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    """TODO(week-1):
      1. For each item: run build_graph().ainvoke({...}) and keep
         the final answer text and the retrieved chunk texts (contexts).
      2. Build a RAGAS dataset with: question, answer, contexts, ground_truth
         (field names differ between RAGAS versions: check the docs of the
         version you installed).
      3. Evaluate with faithfulness and context precision (add context recall).
      4. Write eval/reports/baseline_<date>.md with the scores, plus the
         2-3 worst questions and why they failed (retrieval or generation?).
    """
    items = load_testset()
    raise NotImplementedError(f"TODO(week-1): evaluate {len(items)} questions with RAGAS")


if __name__ == "__main__":
    main()
