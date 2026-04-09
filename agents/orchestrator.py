from __future__ import annotations

from typing import Dict

from agents.base.context import AgentContext
from agents.base.router import should_run_drafting
from agents.document_agent.agent import DocumentAgent
from agents.risk_agent.agent import RiskAgent
from agents.legal_agent.agent import LegalAgent
from agents.drafting_agent.agent import DraftingAgent


class AgentOrchestrator:
    def __init__(self) -> None:
        self.document_agent = DocumentAgent()
        self.risk_agent = RiskAgent()
        self.legal_agent = LegalAgent()
        self.drafting_agent = DraftingAgent()

    def run(self, context: AgentContext) -> Dict[str, object]:
        results = {}

        results["document_agent"] = self.document_agent.run(context)
        if results["document_agent"].status == "review_required":
            return self._finalize(context, results)

        results["risk_agent"] = self.risk_agent.run(context)
        if results["risk_agent"].status == "review_required":
            return self._finalize(context, results)

        results["legal_agent"] = self.legal_agent.run(context)
        if results["legal_agent"].status == "review_required":
            return self._finalize(context, results)

        if should_run_drafting(context, results):
            results["drafting_agent"] = self.drafting_agent.run(context)

        return self._finalize(context, results)

    def _finalize(self, context: AgentContext, results: Dict[str, object]) -> Dict[str, object]:
        return {
            "case_id": context.case_id,
            "trace_id": context.trace_id,
            "results": results,
            "status": self._overall_status(results),
        }

    @staticmethod
    def _overall_status(results: Dict[str, object]) -> str:
        statuses = [r.status for r in results.values()]
        if "failed" in statuses:
            return "failed"
        if "review_required" in statuses:
            return "review_required"
        if "warning" in statuses:
            return "warning"
        return "success"