from pipeline.ingestion.engine import DocumentIngestionEngine
from pipeline.ocr.engine import OCREngine
from pipeline.segmentation.engine import SegmentationEngine
from pipeline.anonymization.engine import AnonymizationEngine
from pipeline.structuring.engine import AdvancedStructuringEngine


def test_advanced_structuring_pipeline():
    ingestion = DocumentIngestionEngine()
    ocr = OCREngine()
    segmentation = SegmentationEngine()
    anonymizer = AnonymizationEngine()
    structurer = AdvancedStructuringEngine()

    manifest = ingestion.ingest("tests/fixtures/sample.jpg")
    ocr_result = ocr.process_document(manifest)
    segmented = segmentation.process_document(ocr_result)
    anon = anonymizer.process(segmented)
    case = structurer.process(segmented, anon)

    assert "acto" in case
    assert "partes" in case
    assert "estructura_juridica" in case
