from __future__ import annotations

from agents.base.agent import BaseAgent
from agents.base.context import AgentContext
from agents.base.result import AgentResult
from agents.base.tracing import trace_span


class RiskAgent(BaseAgent):
    name = "risk_agent"

    def run(self, context: AgentContext) -> AgentResult:
        with trace_span(self.name, {"case_id": context.case_id}) as trace:
            validation = context.validation_report or {}
            flags = validation.get("flags", [])
            errors = validation.get("errors", [])
            warnings = validation.get("warnings", [])

            risk_flags = []
            blocking_issues = []

            if errors:
                risk_flags.extend(errors)
                blocking_issues.extend(errors)

            if warnings:
                risk_flags.extend(warnings)

            if len(blocking_issues) > 0:
                risk_level = "high"
                status = "review_required"
                decision = "high_risk_manual_review"
            elif len(risk_flags) > 0:
                risk_level = "medium"
                status = "warning"
                decision = "medium_risk_continue_with_caution"
            else:
                risk_level = "low"
                status = "success"
                decision = "low_risk_clear"

            return AgentResult(
                agent_name=self.name,
                status=status,
                decision=decision,
                confidence=0.9,
                findings=risk_flags,
                required_actions=["human_review"] if status == "review_required" else [],
                artifacts={
                    "risk_level": risk_level,
                    "risk_flags": risk_flags,
                    "blocking_issues": blocking_issues,
                    "review_required": status == "review_required",
                },
                trace=trace,
            )