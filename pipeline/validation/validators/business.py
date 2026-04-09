# validation/validators/business.py

from pipeline.validation.models import ValidationIssue


def validate_business(doc):
    issues = []

    negocio = doc.get("negocio", {})

    precio = negocio.get("precio")
    forma_pago = negocio.get("forma_pago")

    if precio in (None, "", 0):
        issues.append(
            ValidationIssue(
                code="NO_PRICE",
                severity="error",
                message="No se detectó precio del negocio.",
                field="negocio.precio",
                weight=10.0,
            )
        )

    if (
        forma_pago is None
        or (isinstance(forma_pago, str) and not forma_pago.strip())
        or forma_pago == "por_definir"
    ):
        issues.append(
            ValidationIssue(
                code="PAYMENT_UNDEFINED",
                severity="warning",
                message="Forma de pago no definida.",
                field="negocio.forma_pago",
                weight=5.0,
            )
        )

    return issues


class BusinessRulesValidator:
    def validate(self, doc):
        return validate_business(doc)