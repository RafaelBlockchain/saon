from .engine import ValidationEngine

_engine = ValidationEngine()


def process_document_validation(structured_document):
    return _engine.process_document(structured_document)