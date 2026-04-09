# validation/validators/parties.py

from pipeline.validation.models import ValidationIssue


def validate_parties(doc):
    issues = []

    partes = doc.get("partes", {})

    vendedores = partes.get("vendedores", [])
    compradores = partes.get("compradores", [])

    if not vendedores:
        issues.append(
            ValidationIssue(
                code="NO_SELLER",
                severity="error",
                message="No se detectó vendedor.",
                field="partes.vendedores",
                weight=10.0,
            )
        )

    if not compradores:
        issues.append(
            ValidationIssue(
                code="NO_BUYER",
                severity="error",
                message="No se detectó comprador.",
                field="partes.compradores",
                weight=10.0,
            )
        )

    return issues


class PartiesValidator:
    def validate(self, doc):
        return validate_parties(doc)