from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class LiquidacionSociedadPatrimonialValidator(BaseValidator):
    acto = "liquidacion_sociedad_patrimonial"

    def validate(self, doc):
        return validate_document(doc)