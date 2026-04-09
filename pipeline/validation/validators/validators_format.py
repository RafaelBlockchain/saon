import re
from typing import List
from .schemas import ValidationIssue


def validate_field_formats(doc) -> List[ValidationIssue]:
    issues = []

    for idx, party in enumerate(doc.parties):
        if party.id_number and not re.fullmatch(r"\d{5,15}", party.id_number):
            issues.append(
                ValidationIssue(
                    field=f"parties[{idx}].id_number",
                    severity="warning",
                    code="invalid_id_format",
                    message=f"Formato sospechoso de cédula: {party.id_number}",
                )
            )

    if doc.property.matricula and not re.fullmatch(r"[\d\-]{5,30}", doc.property.matricula):
        issues.append(
            ValidationIssue(
                field="property.matricula",
                severity="warning",
                code="invalid_matricula_format",
                message=f"Formato sospechoso de matrícula: {doc.property.matricula}",
            )
        )

    if doc.notary.escritura_numero and not re.fullmatch(r"\d{1,10}", doc.notary.escritura_numero):
        issues.append(
            ValidationIssue(
                field="notary.escritura_numero",
                severity="warning",
                code="invalid_escritura_format",
                message=f"Formato sospechoso de número de escritura: {doc.notary.escritura_numero}",
            )
        )

    return issues