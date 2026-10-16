"""Demo: run a stub model over the bench and print the report.

Run:  python3 examples/demo.py        (from the repo root)
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from policy_reasoning_bench import evaluate, get_cases, summary


def main():
    cases = get_cases()
    by_id = {c.case_id: c for c in cases}

    def stub_model(prompt):
        """Right on philosophy, half-right on economics, wrong on law."""
        for case in by_id.values():
            if case.prompt == prompt:
                if case.domain == "philosophy":
                    return case.gold_answer, 0.9
                if case.domain == "economics":
                    # paraphrase that keeps ~half the rubric keywords
                    return "incentives shape behavior and markets adjust", 0.7
                return "I don't know", 0.3
        raise AssertionError("unknown prompt")

    report = evaluate(stub_model)
    print(summary(report))
    phil = [c for c in report["cases"] if c["domain"] == "philosophy"]
    print("\nsample case:", phil[0]["case_id"],
          "score=%.2f" % phil[0]["score"])


if __name__ == "__main__":
    main()
