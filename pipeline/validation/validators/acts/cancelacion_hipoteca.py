from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class CancelacionHipotecaValidator(BaseValidator):
    acto = "cancelacion_hipoteca"

    def validate(self, doc):
        return validate_document(doc)