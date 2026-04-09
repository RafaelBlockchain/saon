from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class AclaracionCorreccionValidator(BaseValidator):
    acto = "aclaracion_correccion"

    def validate(self, doc):
        return validate_document(doc)