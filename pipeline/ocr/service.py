from .engine import OCREngine

_engine = OCREngine()


def process_document_ocr(document):
    return _engine.process_document(document)