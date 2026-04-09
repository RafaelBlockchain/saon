from pipeline.validation.validators.base import BaseValidator
from pipeline.validation.engine import validate_document


class AfectacionViviendaValidator(BaseValidator):
    acto = "afectacion_vivienda"

    def validate(self, doc):
        return validate_document(doc)