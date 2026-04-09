from dataclasses import dataclass, field, asdict
from typing import Dict, Any, List, Optional


@dataclass
class DraftSection:
    name: str
    content: str


@dataclass
class DraftDocument:
    document_id: str
    draft_type: str
    title: str
    sections: List[DraftSection] = field(default_factory=list)
    content: str = ""
    is_anonymized: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)