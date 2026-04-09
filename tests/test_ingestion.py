from pipeline.ingestion.engine import DocumentIngestionEngine


def test_ingest_pdf():
    engine = DocumentIngestionEngine()
    manifest = engine.ingest("tests/fixtures/sample.pdf")

    assert manifest.page_count >= 1
    assert manifest.is_pdf is True


def test_ingest_image():
    engine = DocumentIngestionEngine()
    manifest = engine.ingest("tests/fixtures/sample.jpg")

    assert manifest.page_count == 1
    assert manifest.is_image is True
