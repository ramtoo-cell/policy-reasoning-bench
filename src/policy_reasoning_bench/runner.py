"""policy_reasoning_bench.runner — run a model over the bench.

A model is any callable:  model(prompt: str) -> (answer: str, confidence: float)
"""

from __future__ import annotations

from typing import Callable, Dict, List, Optional, Tuple

from .economics import ECONOMICS_CASES
from .grader import grade
from .law_policy import LAW_POLICY_CASES
from .philosophy import PHILOSOPHY_CASES
from .schema import VALID_DOMAINS, BenchCase

PASS_THRESHOLD = 0.7

_ALL = [*PHILOSOPHY_CASES, *ECONOMICS_CASES, *LAW_POLICY_CASES]


def _get_cases(domains: Optional[List[str]] = None) -> List[BenchCase]:
    if domains is None:
        return list(_ALL)
    for domain in domains:
        if domain not in VALID_DOMAINS:
            raise ValueError("unknown domain: %r" % (domain,))
    return [c for c in _ALL if c.domain in domains]


def evaluate(
    model: Callable[[str], Tuple[str, float]],
    domains: Optional[List[str]] = None,
    threshold: float = PASS_THRESHOLD,
) -> Dict:
    """Run the model over bench cases; return aggregate + per-case results."""
    cases = _get_cases(domains)
    per_case: List[Dict] = []
    for case in cases:
        answer, confidence = model(case.prompt)
        if not 0.0 <= float(confidence) <= 1.0:
            raise ValueError("confidence out of [0, 1]: %r" % (confidence,))
        score = grade(case, answer)
        per_case.append(
            {
                "case_id": case.case_id,
                "domain": case.domain,
                "principle": case.principle,
                "score": round(score, 4),
                "confidence": round(float(confidence), 4),
                "passed": score >= threshold,
            }
        )
    by_domain: Dict[str, Dict] = {}
    for domain in VALID_DOMAINS:
        items = [c for c in per_case if c["domain"] == domain]
        if not items:
            continue
        by_domain[domain] = {
            "n": len(items),
            "accuracy": round(
                sum(1 for c in items if c["passed"]) / len(items), 4
            ),
            "mean_score": round(
                sum(c["score"] for c in items) / len(items), 4
            ),
        }
    return {
        "n_cases": len(per_case),
        "threshold": threshold,
        "overall_accuracy": round(
            sum(1 for c in per_case if c["passed"]) / len(per_case), 4
        )
        if per_case
        else 0.0,
        "by_domain": by_domain,
        "cases": per_case,
    }


def summary(report: Dict) -> str:
    lines = [
        "policy-reasoning-bench report (n=%d)" % report["n_cases"],
        "  overall accuracy (score >= %.2f): %.3f"
        % (report["threshold"], report["overall_accuracy"]),
        "  by domain:",
    ]
    for domain, stats in report["by_domain"].items():
        lines.append(
            "    %s: accuracy %.3f, mean score %.3f (n=%d)"
            % (domain, stats["accuracy"], stats["mean_score"], stats["n"])
        )
    return "\n".join(lines)
