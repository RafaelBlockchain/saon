from __future__ import annotations

from agents.base.agent import BaseAgent
from agents.base.context import AgentContext
from agents.base.result import AgentResult
from agents.base.tracing import trace_span


class LegalAgent(BaseAgent):
    name = "legal_agent"

    def run(self, context: AgentContext) -> AgentResult:
        with trace_span(self.name, {"case_id": context.case_id}) as trace:
            structured = context.structured_data or {}

            act_type = structured.get("act_type")
            parties = structured.get("parties", [])
            property_data = structured.get("property", {})

            missing_legal_elements = []

            if not act_type:
                missing_legal_elements.append("missing_act_type")
            if not parties:
                missing_legal_elements.append("missing_parties")
            if not property_data:
                missing_legal_elements.append("missing_property_data")

            if missing_legal_elements:
                sufficiency = "insufficient"
                status = "review_required"
                decision = "legal_insufficiency_detected"
            else:
                sufficiency = "sufficient"
                status = "success"
                decision = "legal_sufficiency_confirmed"

            return AgentResult(
                agent_name=self.name,
                status=status,
                decision=decision,
                confidence=0.88 if status == "success" else 0.5,
                findings=missing_legal_elements,
                required_actions=["human_review"] if status == "review_required" else [],
                artifacts={
                    "act_type": act_type,
                    "legal_sufficiency": sufficiency,
                    "required_legal_elements": ["act_type", "parties", "property"],
                    "missing_legal_elements": missing_legal_elements,
                    "recommended_template": act_type,
                    "special_clauses_required": [],
                },
                trace=trace,
            )