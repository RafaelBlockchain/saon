from core.contracts.documents import DocumentDefinition

DOCUMENT_REGISTRY = {
    "cedula_ciudadania": DocumentDefinition(
        key="cedula_ciudadania",
        label="Cédula de ciudadanía",
        category="identidad",
        critical=True,
        expiry_days=None,
        channels=["presencial", "digital"],
    ),
    "certificado_libertad": DocumentDefinition(
        key="certificado_libertad",
        label="Certificado de tradición y libertad",
        category="inmueble",
        critical=True,
        expiry_days=30,
        channels=["presencial", "digital"],
    ),
}