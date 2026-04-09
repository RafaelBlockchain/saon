from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class DacionEnPagoValidator(BaseValidator):
    acto = "dacion_en_pago"

    def validate(self, doc):
        return validate_document(doc)