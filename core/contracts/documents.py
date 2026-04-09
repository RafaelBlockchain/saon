from dataclasses import dataclass, field
from typing import List, Optional


@dataclass(frozen=True)
class DocumentDefinition:
    key: str
    label: str
    category: str

    critical: bool = False
    expiry_days: Optional[int] = None
    channels: List[str] = field(default_factory=list)