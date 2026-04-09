# validation/validators/required_fields.py

from typing import List
from pipeline.validation.models import ValidationIssue
from pipeline.validation.rules import REQUIRED_FIELDS_BY_ACTO


def validate_required_fields(doc) -> List[ValidationIssue]:
    issues = []

    acto = doc.get("acto", {}).get("principal", "")
    estructura = doc.get("estructura_juridica", {})

    required_fields = REQUIRED_FIELDS_BY_ACTO.get(acto, [])

    for field in required_fields:
        value = estructura.get(field)

        is_missing = (
            value is None
            or (isinstance(value, str) and not value.strip())
            or (isinstance(value, list) and len(value) == 0)
        )

        if is_missing:
            issues.append(
                ValidationIssue(
                    field=field,
                    severity="error",
                    code="MISSING_REQUIRED_FIELD",
                    message=f"Falta campo requerido: {field}",
                    weight=5.0,
                )
            )

    return issues


class RequiredFieldsValidator:
    def validate(self, doc) -> List[ValidationIssue]:
        return validate_required_fields(doc)