from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any, Optional


@dataclass
class TextBlock:
    block_id: str
    page_number: int
    block_type: str
    title: Optional[str]
    text: str
    confidence: float = 0.0
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SegmentedDocument:
    document_id: str
    blocks: List[TextBlock] = field(default_factory=list)
    full_text: str = ""
    block_count: int = 0
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)