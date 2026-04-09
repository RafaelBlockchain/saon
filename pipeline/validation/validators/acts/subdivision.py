from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class SubdivisionValidator(BaseValidator):
    acto = "subdivision"

    def validate(self, doc):
        return validate_document(doc)