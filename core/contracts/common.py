from core.contracts.validations import ValidationProfile

VALIDATION_REGISTRY = {
    "compraventa_inmueble": ValidationProfile(
        key="compraventa_inmueble",
        required_fields=[
            "partes.vendedores",
            "partes.compradores",
            "inmueble.tipo",
            "inmueble.matricula_tokenizada",
            "negocio.precio",
        ],
        required_sections=[
            "comparecencia",
            "objeto",
            "precio",
            "forma_pago",
            "firmas",
        ],
        high_risk_flags=[
            "embargo",
            "patrimonio_familia",
            "afectacion_vivienda",
            "inconsistencia_inmueble",
        ],
    )
}