from typing import List
from pipeline.validation.models import ValidationIssue


def _safe_get(obj, attr, default=None):
    return getattr(obj, attr, default) if obj is not None else default


def validate_consistency(doc) -> List[ValidationIssue]:
    issues = []

    acto = (_safe_get(doc, "acto", "") or "").lower()
    financials = _safe_get(doc, "financials")
    property_obj = _safe_get(doc, "property")
    parties = _safe_get(doc, "parties", []) or []
    notary = _safe_get(doc, "notary")

    if acto == "compraventa":
        if not _safe_get(financials, "valor"):
            issues.append(
                ValidationIssue(
                    field="financials.valor",
                    severity="warning",
                    code="missing_sale_value",
                    message="Compraventa sin valor detectado.",
                )
            )

        if not _safe_get(property_obj, "matricula"):
            issues.append(
                ValidationIssue(
                    field="property.matricula",
                    severity="warning",
                    code="missing_property_registry",
                    message="Compraventa sin matrícula inmobiliaria detectada.",
                )
            )

    if parties and any(not _safe_get(p, "id_number") for p in parties):
        issues.append(
            ValidationIssue(
                field="parties.id_number",
                severity="warning",
                code="missing_party_id",
                message="Uno o más comparecientes no tienen identificación detectada.",
            )
        )

    if _safe_get(notary, "escritura_numero") and not _safe_get(notary, "notaria"):
        issues.append(
            ValidationIssue(
                field="notary.notaria",
                severity="warning",
                code="escritura_without_notary",
                message="Se detectó número de escritura sin notaría asociada.",
            )
        )

    return issues