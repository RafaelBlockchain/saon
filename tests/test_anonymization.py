from pipeline.ingestion.engine import DocumentIngestionEngine
from pipeline.ocr.engine import OCREngine
from pipeline.segmentation.engine import SegmentationEngine
from pipeline.anonymization.engine import AnonymizationEngine
    

def test_anonymization_pipeline():
    ingestion = DocumentIngestionEngine()
    ocr = OCREngine()
    segmentation = SegmentationEngine()
    anonymizer = AnonymizationEngine()

    manifest = ingestion.ingest("tests/fixtures/sample.jpg")
    ocr_result = ocr.process_document(manifest)
    segmented = segmentation.process_document(ocr_result)
    anon = anonymizer.process(segmented)

    assert "<PERSONA_" in anon.anonymized_text
