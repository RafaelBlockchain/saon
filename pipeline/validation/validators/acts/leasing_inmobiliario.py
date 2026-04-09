from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class LeasingInmobiliarioValidator(BaseValidator):
    acto = "leasing_inmobiliario"

    def validate(self, doc):
        return validate_document(doc)