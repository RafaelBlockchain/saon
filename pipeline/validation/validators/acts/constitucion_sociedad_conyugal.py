from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class ConstitucionSociedadValidator(BaseValidator):
    acto = "constitucion_sociedad"

    def validate(self, doc):
        return validate_document(doc)