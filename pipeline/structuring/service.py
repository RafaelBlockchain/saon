from .engine import StructuringEngine

_engine = StructuringEngine()


def process_document_structuring(segmentation_result):
    return _engine.process(segmentation_result)