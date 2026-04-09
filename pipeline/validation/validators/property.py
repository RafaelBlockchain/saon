# validation/validators/property.py

from pipeline.validation.models import ValidationIssue


def validate_property(doc):
    issues = []

    inmueble = doc.get("inmueble", {})

    property_type = inmueble.get("tipo")
    matricula = inmueble.get("matricula_tokenizada")

    if not property_type or (isinstance(property_type, str) and not property_type.strip()):
        issues.append(
            ValidationIssue(
                code="NO_PROPERTY_TYPE",
                severity="error",
                message="No se detectó tipo de inmueble.",
                field="inmueble.tipo",
                weight=5.0,
            )
        )

    if not matricula or (isinstance(matricula, str) and not matricula.strip()):
        issues.append(
            ValidationIssue(
                code="NO_MATRICULA",
                severity="warning",
                message="No se detectó matrícula inmobiliaria.",
                field="inmueble.matricula_tokenizada",
                weight=3.0,
            )
        )

    return issues


class PropertyValidator:
    def validate(self, doc):
        return validate_property(doc)