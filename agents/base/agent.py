from __future__ import annotations

from abc import ABC, abstractmethod

from .context import AgentContext
from .result import AgentResult


class BaseAgent(ABC):
    name: str = "base_agent"

    @abstractmethod
    def run(self, context: AgentContext) -> AgentResult:
        raise NotImplementedError