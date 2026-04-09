import re
from typing import List
from pipeline.validation.models import ValidationIssue


def _safe_get(obj, attr, default=None):
    return getattr(obj, attr, default) if obj is not None else default


def validate_field_formats(doc) -> List[ValidationIssue]:
    issues = []

    parties = _safe_get(doc, "parties", []) or []
    property_obj = _safe_get(doc, "property")
    notary = _safe_get(doc, "notary")

    for idx, party in enumerate(parties):
        id_number = _safe_get(party, "id_number")
        if id_number and not re.fullmatch(r"\d{5,15}", str(id_number)):
            issues.append(
                ValidationIssue(
                    field=f"parties[{idx}].id_number",
                    severity="warning",
                    code="invalid_id_format",
                    message=f"Formato sospechoso de cédula: {id_number}",
                )
            )

    matricula = _safe_get(property_obj, "matricula")
    if matricula and not re.fullmatch(r"[\d\-]{5,30}", str(matricula)):
        issues.append(
            ValidationIssue(
                field="property.matricula",
                severity="warning",
                code="invalid_matricula_format",
                message=f"Formato sospechoso de matrícula: {matricula}",
            )
        )

    escritura_numero = _safe_get(notary, "escritura_numero")
    if escritura_numero and not re.fullmatch(r"\d{1,10}", str(escritura_numero)):
        issues.append(
            ValidationIssue(
                field="notary.escritura_numero",
                severity="warning",
                code="invalid_escritura_format",
                message=f"Formato sospechoso de número de escritura: {escritura_numero}",
            )
        )

    return issues