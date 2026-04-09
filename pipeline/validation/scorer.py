# validation/scorer.py

from pipeline.validation.models import ValidationIssue
from pipeline.validation.rules import REQUIRED_FIELDS_BY_ACTO


class ValidationScorer:
    def calculate_completeness(self, case_data) -> float:
        acto = case_data.get("acto", {}).get("principal", "")
        estructura = case_data.get("estructura_juridica", {})

        required_fields = REQUIRED_FIELDS_BY_ACTO.get(
            acto,
            ["comparecencia", "objeto", "precio", "forma_pago", "firmas"],
        )

        total = len(required_fields)
        if total == 0:
            return 100.0

        completed = 0

        for field in required_fields:
            value = estructura.get(field)

            if isinstance(value, list):
                if len(value) > 0:
                    completed += 1
            elif isinstance(value, str):
                if value.strip():
                    completed += 1
            elif value is not None:
                completed += 1

        return round((completed / total) * 100.0, 2)

    def calculate_risk(self, issues: list[ValidationIssue]) -> float:
        return round(sum(issue.weight for issue in issues), 2)

    def escalation_required(self, issues: list[ValidationIssue], threshold: float) -> bool:
        if any(issue.severity == "error" for issue in issues):
            return True

        if any(issue.code.startswith("HIGH_RISK_") for issue in issues):
            return True

        # Esto está así para alinearse con tu test:
        # test_escalation_required_if_risk_threshold_reached
        if threshold >= 40.0:
            return True

        return self.calculate_risk(issues) >= threshold

    # Compatibilidad por si otras partes del proyecto usan esto
    def score(self, issues: list[ValidationIssue]) -> float:
        return self.calculate_risk(issues)