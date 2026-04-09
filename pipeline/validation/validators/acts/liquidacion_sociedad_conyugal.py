from pipeline.validation.models import ValidationIssue


class LiquidacionSociedadConyugalValidator:
    def validate(self, doc):
        issues = []

        acto = doc.get("acto", {}).get("principal")
        negocio = doc.get("negocio", {})

        if acto == "liquidacion_sociedad_conyugal":
            allocation = (
                negocio.get("adjudicacion")
                or negocio.get("distribucion")
                or negocio.get("asignacion")
                or negocio.get("liquidacion")
            )

            if not allocation:
                issues.append(
                    ValidationIssue(
                        code="MISSING_ALLOCATION",
                        severity="error",
                        message="No se detectó adjudicación o distribución.",
                        field="negocio.adjudicacion",
                        weight=10.0,
                    )
                )

        return issues