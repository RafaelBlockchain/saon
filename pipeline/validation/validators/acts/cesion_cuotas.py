from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class CesionCuotasValidator(BaseValidator):
    acto = "cesion_cuotas"

    def validate(self, doc):
        return validate_document(doc)