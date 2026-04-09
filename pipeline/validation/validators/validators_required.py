from typing import List
from .schemas import ValidationIssue


def validate_required_fields(doc) -> List[ValidationIssue]:
    issues = []

    if not doc.acto:
        issues.append(
            ValidationIssue(
                field="acto",
                severity="warning",
                code="missing_acto",
                message="No se detectó el acto jurídico del documento.",
            )
        )

    if not doc.parties:
        issues.append(
            ValidationIssue(
                field="parties",
                severity="error",
                code="missing_parties",
                message="No se detectaron comparecientes.",
            )
        )

    if not doc.notary.notaria:
        issues.append(
            ValidationIssue(
                field="notary.notaria",
                severity="warning",
                code="missing_notary",
                message="No se detectó número de notaría.",
            )
        )

    if not doc.notary.escritura_numero:
        issues.append(
            ValidationIssue(
                field="notary.escritura_numero",
                severity="warning",
                code="missing_escritura_numero",
                message="No se detectó número de escritura.",
            )
        )

    if not doc.property.matricula:
        issues.append(
            ValidationIssue(
                field="property.matricula",
                severity="warning",
                code="missing_matricula",
                message="No se detectó matrícula inmobiliaria.",
            )
        )

    if not doc.dates.fecha_documento:
        issues.append(
            ValidationIssue(
                field="dates.fecha_documento",
                severity="warning",
                code="missing_fecha_documento",
                message="No se detectó fecha del documento.",
            )
        )

    return issues