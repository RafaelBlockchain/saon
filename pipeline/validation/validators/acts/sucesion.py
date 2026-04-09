from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class SucesionValidator(BaseValidator):
    acto = "sucesion"

    def validate(self, doc):
        return validate_document(doc)