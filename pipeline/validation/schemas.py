from dataclasses import dataclass, field, asdict
from typing import Dict, Any, List, Optional


@dataclass
class ValidationIssue:
    field: str
    severity: str   # "info" | "warning" | "error"
    code: str
    message: str


@dataclass
class ValidationSummary:
    score: float
    is_valid: bool
    requires_review: bool
    error_count: int
    warning_count: int
    info_count: int


@dataclass
class ValidatedDocument:
    document_id: str
    acto: Optional[str]
    is_valid: bool
    requires_review: bool
    issues: List[ValidationIssue] = field(default_factory=list)
    summary: Optional[ValidationSummary] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)