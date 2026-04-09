from pipeline.validation.models import ValidationIssue


class ConstitucionSociedadValidator:
    def validate(self, doc):
        issues = []

        acto = doc.get("acto", {}).get("principal")
        negocio = doc.get("negocio", {})

        if acto == "constitucion_sociedad":
            capital = (
                negocio.get("capital_social")
                or negocio.get("capital")
                or negocio.get("aporte_social")
            )

            if capital in (None, "", 0):
                issues.append(
                    ValidationIssue(
                        code="MISSING_SHARE_CAPITAL",
                        severity="error",
                        message="No se detectó capital social.",
                        field="negocio.capital_social",
                        weight=10.0,
                    )
                )

        return issues