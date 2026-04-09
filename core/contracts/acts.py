from dataclasses import dataclass, field
from typing import List, Optional


@dataclass(frozen=True)
class ActDefinition:
    key: str
    label: str
    category: str
    subtype: Optional[str] = None

    required_documents: List[str] = field(default_factory=list)
    required_sections: List[str] = field(default_factory=list)

    validation_profile: Optional[str] = None
    template_key: Optional[str] = None

    risk_flags: List[str] = field(default_factory=list)