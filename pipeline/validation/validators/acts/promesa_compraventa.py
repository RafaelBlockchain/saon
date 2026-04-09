from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class PromesaCompraventaValidator(BaseValidator):
    acto = "promesa_compraventa"

    def validate(self, doc):
        return validate_document(doc)