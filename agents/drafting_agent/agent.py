from __future__ import annotations

from agents.base.agent import BaseAgent
from agents.base.context import AgentContext
from agents.base.result import AgentResult
from agents.base.tracing import trace_span


class DraftingAgent(BaseAgent):
    name = "drafting_agent"

    def run(self, context: AgentContext) -> AgentResult:
        with trace_span(self.name, {"case_id": context.case_id}) as trace:
            structured = context.structured_data or {}
            act_type = structured.get("act_type", "ACTO_NO_DEFINIDO")
            parties = structured.get("parties", [])
            property_data = structured.get("property", {})

            draft_text = (
                f"MINUTA PRELIMINAR\n\n"
                f"Tipo de acto: {act_type}\n"
                f"Partes: {len(parties)}\n"
                f"Inmueble identificado: {'sí' if property_data else 'no'}\n\n"
                f"[BORRADOR GENERADO PARA REVISIÓN]\n"
            )

            unresolved = []
            if act_type == "ACTO_NO_DEFINIDO":
                unresolved.append("missing_act_type")
            if not parties:
                unresolved.append("missing_parties")
            if not property_data:
                unresolved.append("missing_property_data")

            status = "warning" if unresolved else "success"
            decision = "draft_generated"

            return AgentResult(
                agent_name=self.name,
                status=status,
                decision=decision,
                confidence=0.75,
                findings=unresolved,
                artifacts={
                    "draft_text": draft_text,
                    "template_used": act_type,
                    "clauses_used": [],
                    "unresolved_placeholders": unresolved,
                    "review_notes": ["Validar consistencia jurídica antes de firma."],
                },
                trace=trace,
            )