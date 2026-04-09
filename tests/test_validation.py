from pipeline.ingestion.engine import DocumentIngestionEngine
from pipeline.ocr.engine import OCREngine
from pipeline.segmentation.engine import SegmentationEngine
from pipeline.anonymization.engine import AnonymizationEngine
from pipeline.structuring.engine import AdvancedStructuringEngine
from pipeline.validation.engine import ValidationEngine


def test_validation_pipeline():
    ingestion = DocumentIngestionEngine()
    ocr = OCREngine()
    segmentation = SegmentationEngine()
    anonymizer = AnonymizationEngine()
    structurer = AdvancedStructuringEngine()
    validator = ValidationEngine()

    manifest = ingestion.ingest("tests/fixtures/sample.jpg")
    ocr_result = ocr.process_document(manifest)
    segmented = segmentation.process_document(ocr_result)
    anon = anonymizer.process(segmented)
    case = structurer.process(segmented, anon)
    validation = validator.process(case)

    assert hasattr(validation, "is_valid")
    assert hasattr(validation, "risk_score")
