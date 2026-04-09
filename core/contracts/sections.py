from dataclasses import dataclass, field
from typing import List


@dataclass(frozen=True)
class SectionDefinition:
    key: str
    patterns: List[str]

    required: bool = False
    orden: int = 999
    aliases: List[str] = field(default_factory=list)