from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class LiquidacionSociedadConyugalValidator(BaseValidator):
    acto = "liquidacion_sociedad_conyugal"

    def validate(self, doc):
        return validate_document(doc)