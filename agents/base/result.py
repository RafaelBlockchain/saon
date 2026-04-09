from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


VALID_STATUSES = {"success", "warning", "failed", "review_required"}


@dataclass(slots=True)
class AgentResult:
    agent_name: str
    status: str
    decision: str
    confidence: float = 0.0
    findings: List[str] = field(default_factory=list)
    required_actions: List[str] = field(default_factory=list)
    artifacts: Dict[str, Any] = field(default_factory=dict)
    errors: List[str] = field(default_factory=list)
    trace: Dict[str, Any] = field(default_factory=dict)

    def is_success(self) -> bool:
        return self.status == "success"

    def needs_review(self) -> bool:
        return self.status == "review_required"

    def failed(self) -> bool:
        return self.status == "failed"