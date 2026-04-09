from dataclasses import dataclass


@dataclass(frozen=True)
class TemplateBlockDefinition:
    key: str
    description: str
    required: bool = False