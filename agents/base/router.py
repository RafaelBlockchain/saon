from __future__ import annotations

from .context import AgentContext


def should_run_drafting(context: AgentContext, prior_results: dict) -> bool:
    risk = prior_results.get("risk_agent")
    legal = prior_results.get("legal_agent")

    if not risk or not legal:
        return False

    if risk.status in {"failed", "review_required"}:
        return False

    if legal.status in {"failed", "review_required"}:
        return False

    return True