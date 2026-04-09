from typing import List
from .schemas import ValidationIssue


def validate_consistency(doc) -> List[ValidationIssue]:
    issues = []

    acto = (doc.acto or "").lower()

    if acto == "compraventa":
        if not doc.financials.valor:
            issues.append(
                ValidationIssue(
                    field="financials.valor",
                    severity="warning",
                    code="missing_sale_value",
                    message="Compraventa sin valor detectado.",
                )
            )

        if not doc.property.matricula:
            issues.append(
                ValidationIssue(
                    field="property.matricula",
                    severity="warning",
                    code="missing_property_registry",
                    message="Compraventa sin matrícula inmobiliaria detectada.",
                )
            )

    if doc.parties and any(not p.id_number for p in doc.parties):
        issues.append(
            ValidationIssue(
                field="parties.id_number",
                severity="warning",
                code="missing_party_id",
                message="Uno o más comparecientes no tienen identificación detectada.",
            )
        )

    if doc.notary.escritura_numero and not doc.notary.notaria:
        issues.append(
            ValidationIssue(
                field="notary.notaria",
                severity="warning",
                code="escritura_without_notary",
                message="Se detectó número de escritura sin notaría asociada.",
            )
        )

    return issues