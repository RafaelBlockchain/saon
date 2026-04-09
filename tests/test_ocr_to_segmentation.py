def test_ocr_to_segmentation():
    normalized_document = build_real_manifest()

    ocr_result = process_document_ocr(normalized_document)
    segmentation_result = process_document_segmentation(ocr_result)

    assert ocr_result.full_text != ""
    assert segmentation_result.document_id == normalized_document.document_id
    assert segmentation_result.block_count > 0