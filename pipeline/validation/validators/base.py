from pipeline.validation.models import ValidationResult


class BaseValidator:
    acto = None

    def validate(self, doc) -> ValidationResult:
        raise NotImplementedError("Cada validator debe implementar validate(doc)")