from dataclasses import dataclass, field
from typing import List


@dataclass(frozen=True)
class ValidationProfile:
    key: str
    required_fields: List[str] = field(default_factory=list)
    required_sections: List[str] = field(default_factory=list)
    high_risk_flags: List[str] = field(default_factory=list)