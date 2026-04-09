from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class CesionDerechosValidator(BaseValidator):
    acto = "cesion_derechos"

    def validate(self, doc):
        return validate_document(doc)