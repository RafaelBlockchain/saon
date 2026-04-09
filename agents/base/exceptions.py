class AgentError(Exception):
    """Base error for all agent-related failures."""


class AgentInputError(AgentError):
    """Raised when the agent receives invalid or incomplete input."""


class AgentExecutionError(AgentError):
    """Raised when the agent fails during execution."""


class AgentInsufficientData(AgentError):
    """Raised when the agent cannot proceed due to missing data."""


class AgentPolicyViolation(AgentError):
    """Raised when the agent attempts a forbidden or invalid action."""