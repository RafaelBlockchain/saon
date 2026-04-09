from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class PermutaValidator(BaseValidator):
    acto = "permuta"

    def validate(self, doc):
        return validate_document(doc)