from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class NudaPropiedadValidator(BaseValidator):
    acto = "nuda_propiedad"

    def validate(self, doc):
        return validate_document(doc)