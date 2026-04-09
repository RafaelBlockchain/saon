from core.contracts.entities import EntityDefinition

ENTITY_REGISTRY = {
    "persona": EntityDefinition(
        key="persona",
        token="PERSONA",
        patterns=[
            r"\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+\s[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+",
        ],
        roles=["vendedor", "comprador"],
        entity_type="persona",
    ),
    "cc": EntityDefinition(
        key="cc",
        token="CC",
        patterns=[r"\b\d{6,10}\b"],
        entity_type="identificacion",
    ),
}