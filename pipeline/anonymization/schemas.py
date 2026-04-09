from dataclasses import dataclass, field, asdict
from typing import Dict, Any, List, Optional


@dataclass
class AnonymizedParty:
    original_name: Optional[str] = None
    anonymized_name: Optional[str] = None
    original_id_number: Optional[str] = None
    anonymized_id_number: Optional[str] = None
    role: Optional[str] = None


@dataclass
class AnonymizedDocument:
    document_id: str
    acto: Optional[str]
    anonymized_parties: List[AnonymizedParty] = field(default_factory=list)
    anonymized_segments: Dict[str, str] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)