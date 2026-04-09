from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass(slots=True)
class AgentContext:
    case_id: str
    documents: List[Dict[str, Any]] = field(default_factory=list)
    structured_data: Dict[str, Any] = field(default_factory=dict)
    validation_report: Dict[str, Any] = field(default_factory=dict)
    pipeline_artifacts: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)
    trace_id: Optional[str] = None

    def get_case_type(self) -> Optional[str]:
        return self.structured_data.get("act_type")

    def get_parties(self) -> List[Dict[str, Any]]:
        return self.structured_data.get("parties", [])

    def get_flags(self) -> List[str]:
        return self.validation_report.get("flags", [])