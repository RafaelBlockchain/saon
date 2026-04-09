from .engine import SegmentationEngine

_engine = SegmentationEngine()


def process_document_segmentation(ocr_result):
    return _engine.process_document(ocr_result)