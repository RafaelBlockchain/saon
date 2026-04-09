from __future__ import annotations

from agents.base.agent import BaseAgent
from agents.base.context import AgentContext
from agents.base.result import AgentResult
from agents.base.tracing import trace_span


class DocumentAgent(BaseAgent):
    name = "document_agent"

    def run(self, context: AgentContext) -> AgentResult:
        with trace_span(self.name, {"case_id": context.case_id}) as trace:
            documents = context.documents or []
            structured = context.structured_data or {}

            doc_types = [doc.get("type", "unknown") for doc in documents]
            parties = structured.get("parties", [])
            act_type = structured.get("act_type")

            missing_documents = []
            if not documents:
                missing_documents.append("no_documents_uploaded")
            if not act_type:
                missing_documents.append("missing_act_type")
            if not parties:
                missing_documents.append("missing_parties")

            status = "success" if not missing_documents else "review_required"
            decision = "document_context_ready" if status == "success" else "document_context_incomplete"

            return AgentResult(
                agent_name=self.name,
                status=status,
                decision=decision,
                confidence=0.85 if status == "success" else 0.45,
                findings=missing_documents,
                artifacts={
                    "document_types_detected": doc_types,
                    "relevant_entities": parties,
                    "document_quality_flags": [],
                    "evidence_map": {
                        "document_count": len(documents),
                        "has_act_type": bool(act_type),
                        "has_parties": bool(parties),
                    },
                },
                trace=trace,
            )