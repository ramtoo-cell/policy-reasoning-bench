"""policy_reasoning_bench.grader — rubric-based scoring.

Score = sum over criteria of weight * (keyword hit rate). A stated
heuristic: it measures whether the answer engages the rubric's concepts,
not whether its reasoning is valid.
"""

from __future__ import annotations

from .schema import BenchCase


def grade(case: BenchCase, answer: str) -> float:
    text = answer.lower()
    total = 0.0
    for criterion in case.rubric:
        if not criterion.keywords:
            continue
        hits = sum(1 for kw in criterion.keywords if kw.lower() in text)
        total += criterion.weight * (hits / len(criterion.keywords))
    return max(0.0, min(1.0, total))
