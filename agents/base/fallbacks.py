from __future__ import annotations

from .result import AgentResult


def review_required_result(agent_name: str, reason: str) -> AgentResult:
    return AgentResult(
        agent_name=agent_name,
        status="review_required",
        decision="manual_review_required",
        confidence=0.0,
        findings=[reason],
        required_actions=["human_review"],
    )


def failed_result(agent_name: str, error: str) -> AgentResult:
    return AgentResult(
        agent_name=agent_name,
        status="failed",
        decision="agent_failed",
        confidence=0.0,
        errors=[error],
    )