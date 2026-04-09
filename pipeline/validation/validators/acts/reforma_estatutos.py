from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class ReformaEstatutosValidator(BaseValidator):
    acto = "reforma_estatutos"

    def validate(self, doc):
        return validate_document(doc)