from core.contracts.templates import TemplateBlockDefinition

TEMPLATE_BLOCK_REGISTRY = {
    "comparecencia": TemplateBlockDefinition(
        key="comparecencia",
        description="Bloque de comparecencia",
        required=True,
    ),
}

ACT_TEMPLATE_REGISTRY = {
    "compraventa_inmueble": [
        "comparecencia",
        "precio",
    ]
}