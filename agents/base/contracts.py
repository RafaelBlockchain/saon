from typing import Literal

AgentStatus = Literal["success", "warning", "failed", "review_required"]

RISK_LEVELS = {"low", "medium", "high"}
LEGAL_SUFFICIENCY = {"sufficient", "insufficient", "conditional"}