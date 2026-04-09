from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class ReglamentoPropiedadHorizontalValidator(BaseValidator):
    acto = "reglamento_propiedad_horizontal"

    def validate(self, doc):
        return validate_document(doc)