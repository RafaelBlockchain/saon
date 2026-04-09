from core.contracts.sections import SectionDefinition

SECTION_REGISTRY = {
    "comparecencia": SectionDefinition(
        key="comparecencia",
        patterns=[r"\bcomparecen\b"],
        required=True,
        orden=10,
    ),
    "precio": SectionDefinition(
        key="precio",
        patterns=[r"\bprecio\b"],
        required=True,
        orden=30,
    ),
}