from typing import List

from pipeline.ocr.schemas import OCRDocumentResult
from pipeline.segmentation.schemas import SegmentedDocument, TextBlock
from pipeline.segmentation.splitter import split_text_into_blocks
from pipeline.segmentation.classifier import classify_block
from pipeline.segmentation.persistence import save_segmented_document


class SegmentationEngine:
    def __init__(self, persist: bool = True):
        self.persist = persist

    def process_document(self, ocr_result: OCRDocumentResult) -> SegmentedDocument:
        blocks: List[TextBlock] = []
        block_counter = 1

        for page in ocr_result.pages:
            text_blocks = split_text_into_blocks(page.text)

            for block_text in text_blocks:
                block_type, confidence = classify_block(block_text)

                title = block_text.split("\n")[0][:120] if "\n" in block_text else block_text[:120]

                block = TextBlock(
                    block_id=f"{ocr_result.document_id}_block_{block_counter:03d}",
                    page_number=page.page_number,
                    block_type=block_type,
                    title=title,
                    text=block_text,
                    confidence=confidence,
                    metadata={
                        "source": "ocr_segmentation",
                    },
                )

                blocks.append(block)
                block_counter += 1

        result = SegmentedDocument(
            document_id=ocr_result.document_id,
            blocks=blocks,
            full_text=ocr_result.full_text,
            block_count=len(blocks),
            metadata={
                "pipeline_stage": "segmentation_completed",
                "source_pages": len(ocr_result.pages),
                "review_required": ocr_result.review_required,
                "next_recommended_stage": "structured_extraction",
            },
        )

        if self.persist:
            save_segmented_document(result)

        return result