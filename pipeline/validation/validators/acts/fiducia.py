from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class FiduciaValidator(BaseValidator):
    acto = "fiducia"

    def validate(self, doc):
        return validate_document(doc)