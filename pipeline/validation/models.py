from dataclasses import dataclass, asdict, field
from typing import Dict, Any, List


VALID_SEVERITIES = ("info", "warning", "error")


@dataclass
class ValidationIssue:
    code: str
    severity: str
    message: str
    field: str
    weight: float = 1.0
    blocking: bool = False
    requires_human_review: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        if not isinstance(self.code, str) or not self.code.strip():
            raise ValueError("code es obligatorio")

        if not isinstance(self.severity, str):
            raise ValueError("severity debe ser string")

        self.severity = self.severity.strip().lower()

        if self.severity not in VALID_SEVERITIES:
            raise ValueError(f"severity inválida: {self.severity}")

        if not isinstance(self.message, str) or not self.message.strip():
            raise ValueError("message es obligatorio")

        if not isinstance(self.field, str) or not self.field.strip():
            raise ValueError("field es obligatorio")

        if self.weight < 0:
            raise ValueError("weight no puede ser negativo")

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ValidationResult:
    document_id: str
    case_id: str
    is_valid: bool
    completeness_score: float
    risk_score: float
    escalation_required: bool
    issues: List[ValidationIssue] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        self.completeness_score = round(float(self.completeness_score), 2)
        self.risk_score = round(float(self.risk_score), 2)

        if not (0.0 <= self.completeness_score <= 100.0):
            raise ValueError("completeness_score debe estar entre 0 y 100")

        if not (0.0 <= self.risk_score <= 100.0):
            raise ValueError("risk_score debe estar entre 0 y 100")

        if not isinstance(self.document_id, str) or not self.document_id.strip():
            raise ValueError("document_id es obligatorio")

        if not isinstance(self.case_id, str) or not self.case_id.strip():
            raise ValueError("case_id es obligatorio")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "document_id": self.document_id,
            "case_id": self.case_id,
            "is_valid": self.is_valid,
            "completeness_score": self.completeness_score,
            "risk_score": self.risk_score,
            "escalation_required": self.escalation_required,
            "issues": [issue.to_dict() for issue in self.issues],
            "metadata": self.metadata,
        }