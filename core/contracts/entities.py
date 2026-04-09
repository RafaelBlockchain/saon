from dataclasses import dataclass, field
from typing import List


@dataclass(frozen=True)
class EntityDefinition:
    key: str
    token: str
    patterns: List[str]

    anonymize: bool = True
    roles: List[str] = field(default_factory=list)
    entity_type: str = "generic"