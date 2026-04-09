from core.contracts.acts import ActDefinition

ACT_REGISTRY = {
    "compraventa_inmueble": ActDefinition(
        key="compraventa_inmueble",
        label="Compraventa de inmueble",
        category="inmobiliario",
        required_documents=[
            "cedula_ciudadania",
            "certificado_libertad",
        ],
        required_sections=[
            "comparecencia",
            "objeto",
            "precio",
            "firmas",
        ],
        validation_profile="compraventa_inmueble",
        template_key="compraventa_inmueble",
    )
}