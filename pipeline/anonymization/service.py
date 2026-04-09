from .engine import AnonymizationEngine

_engine = AnonymizationEngine()


def process_document_anonymization(structured_document, validation_document=None):
    return _engine.process_document(
        structured_doc=structured_document,
        validation_doc=validation_document,
        segments=structured_document.raw_segments,
    )