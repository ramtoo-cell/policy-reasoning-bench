"""policy_reasoning_bench — 72 hand-built conceptual-reasoning cases.

Domains: philosophy (24), economics (24), law_policy (24).
"""

from typing import Dict, List, Optional

from .economics import ECONOMICS_CASES
from .grader import grade
from .law_policy import LAW_POLICY_CASES
from .philosophy import PHILOSOPHY_CASES
from .runner import PASS_THRESHOLD, evaluate, summary
from .schema import VALID_DOMAINS, BenchCase, RubricCriterion, validate

_ALL_CASES: List[BenchCase] = [
    *PHILOSOPHY_CASES,
    *ECONOMICS_CASES,
    *LAW_POLICY_CASES,
]


def get_cases(domains: Optional[List[str]] = None) -> List[BenchCase]:
    """Return bench cases, optionally filtered to the given domains."""
    if domains is None:
        return list(_ALL_CASES)
    for domain in domains:
        if domain not in VALID_DOMAINS:
            raise ValueError("unknown domain: %r" % (domain,))
    return [c for c in _ALL_CASES if c.domain in domains]


def case_counts() -> Dict[str, int]:
    counts: Dict[str, int] = {d: 0 for d in VALID_DOMAINS}
    for case in _ALL_CASES:
        counts[case.domain] += 1
    return counts


def to_harness_cases():
    """Convert bench cases to reasoning_eval_harness TaskCases.

    Imports reasoning_eval_harness lazily so this package has no hard
    dependency on it.
    """
    from reasoning_eval_harness import RubricCriterion as HarnessCriterion
    from reasoning_eval_harness import TaskCase

    return [
        TaskCase(
            case_id=case.case_id,
            prompt=case.prompt,
            gold_answer=case.gold_answer,
            domain=case.domain,
            tags=[case.principle],
            rubric=[
                HarnessCriterion(
                    name=c.criterion,
                    keywords=list(c.keywords),
                    weight=c.weight,
                )
                for c in case.rubric
            ],
        )
        for case in _ALL_CASES
    ]


__all__ = [
    "VALID_DOMAINS",
    "PASS_THRESHOLD",
    "BenchCase",
    "RubricCriterion",
    "ECONOMICS_CASES",
    "LAW_POLICY_CASES",
    "PHILOSOPHY_CASES",
    "case_counts",
    "evaluate",
    "get_cases",
    "grade",
    "summary",
    "to_harness_cases",
    "validate",
]
