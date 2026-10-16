"""policy_reasoning_bench.schema — case data model and validation.

Every case carries: prompt, gold answer, grading rubric, the principle it
tests, and a note on why it tests reasoning rather than recall.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Tuple

VALID_DOMAINS = ("philosophy", "economics", "law_policy")


@dataclass(frozen=True)
class RubricCriterion:
    """One graded criterion.

    `keywords` must appear (case-insensitively) in the gold answer; this is
    enforced by the test suite as a self-consistency check. `weight` values
    across a case's rubric must sum to 1.0.
    """

    criterion: str
    keywords: Tuple[str, ...]
    weight: float


@dataclass(frozen=True)
class BenchCase:
    case_id: str
    domain: str  # one of VALID_DOMAINS
    principle: str  # the concept/principle the case tests
    prompt: str
    gold_answer: str
    rubric: Tuple[RubricCriterion, ...]
    reasoning_note: str  # why this tests reasoning rather than recall


def validate(case: BenchCase) -> List[str]:
    """Return a list of problems with the case; empty means valid."""
    problems: List[str] = []
    if not case.case_id.strip():
        problems.append("empty case_id")
    if case.domain not in VALID_DOMAINS:
        problems.append("bad domain %r" % (case.domain,))
    if not case.principle.strip():
        problems.append("empty principle")
    if not case.prompt.strip():
        problems.append("empty prompt")
    if not case.gold_answer.strip():
        problems.append("empty gold_answer")
    if not case.reasoning_note.strip():
        problems.append("empty reasoning_note")
    if not case.rubric:
        problems.append("empty rubric")
    total = sum(c.weight for c in case.rubric)
    if abs(total - 1.0) > 1e-9:
        problems.append("rubric weights sum to %r, not 1.0" % (total,))
    for criterion in case.rubric:
        if not criterion.criterion.strip():
            problems.append("empty criterion text")
        if not criterion.keywords:
            problems.append("criterion %r has no keywords" % criterion.criterion)
        if not (0.0 < criterion.weight <= 1.0):
            problems.append(
                "criterion %r has out-of-range weight %r"
                % (criterion.criterion, criterion.weight)
            )
    return problems
