from dataclasses import dataclass, field, asdict
from typing import Optional, List, Dict, Any


@dataclass
class OCRWord:
    text: str
    confidence: float
    bbox: Optional[List[int]] = None


@dataclass
class OCRLine:
    text: str
    confidence: float
    bbox: Optional[List[int]] = None


@dataclass
class OCRPageResult:
    page_number: int
    text: str
    confidence: float
    words: List[OCRWord] = field(default_factory=list)
    lines: List[OCRLine] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class OCRDocumentResult:
    document_id: str
    pages: List[OCRPageResult] = field(default_factory=list)
    full_text: str = ""
    average_confidence: float = 0.0
    review_required: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)