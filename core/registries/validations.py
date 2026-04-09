from core.contracts.validations import ValidationProfile

VALIDATION_REGISTRY = {
    "compraventa_inmueble": ValidationProfile(
        key="compraventa_inmueble",
        required_fields=[
            "partes.vendedores",
            "partes.compradores",
            "negocio.precio",
        ],
        required_sections=[
            "comparecencia",
            "precio",
        ],
        high_risk_flags=[
            "embargo",
        ],
    )
}