from typing import List

from pipeline.ingestion.schemas import NormalizedDocument
from pipeline.ocr.schemas import (
    OCRDocumentResult,
    OCRPageResult,
    OCRWord,
    OCRLine,
)
from pipeline.ocr.extractor import extract_page_ocr
from pipeline.ocr.cleaner import OCRTextCleaner
from pipeline.ocr.quality import OCRQualityScorer
from pipeline.ocr.persistence import save_ocr_result


class OCREngine:
    def __init__(self, language: str = "spa", persist: bool = True):
        self.language = language
        self.persist = persist
        self.cleaner = OCRTextCleaner()
        self.quality = OCRQualityScorer()

    def process_document(self, document: NormalizedDocument) -> OCRDocumentResult:
        page_results: List[OCRPageResult] = []

        for page in document.pages:
            try:
                image_to_use = page.preprocessed_path or page.image_path

                raw_result = extract_page_ocr(
                    image_path=image_to_use,
                    page_number=page.page_number,
                    language=self.language,
                )

                cleaned_text = self.cleaner.clean_text(raw_result["text"])

                words = [OCRWord(**w) for w in raw_result.get("words", [])]
                lines = [OCRLine(**l) for l in raw_result.get("lines", [])]

                page_result = OCRPageResult(
                    page_number=page.page_number,
                    text=cleaned_text,
                    confidence=raw_result["confidence"],
                    words=words,
                    lines=lines,
                    metadata={
                        "status": "ok",
                        "image_path": image_to_use,
                    },
                )

            except Exception as e:
                page_result = OCRPageResult(
                    page_number=page.page_number,
                    text="",
                    confidence=0.0,
                    words=[],
                    lines=[],
                    metadata={
                        "status": "error",
                        "image_path": page.preprocessed_path or page.image_path,
                        "error_type": type(e).__name__,
                        "error_message": str(e),
                    },
                )

            page_results.append(page_result)

        full_text = "\n\n".join(
            p.text.strip() for p in page_results if p.text.strip()
        )

        avg_confidence, review_required = self.quality.score(page_results, full_text)

        document_result = OCRDocumentResult(
            document_id=document.document_id,
            pages=page_results,
            full_text=self.cleaner.clean_text(full_text),
            average_confidence=avg_confidence,
            review_required=review_required,
            metadata={
                "pipeline_stage": "ocr_completed",
                "pages_processed": len(page_results),
                "ocr_engine": "tesseract",
                "language": self.language,
                "source_document_type": (
                    document.classification.document_type
                    if document.classification
                    else None
                ),
                "ocr_strategy": str(document.ocr_strategy),
                "next_recommended_stage": (
                    "human_review" if review_required else "segmentation"
                ),
            },
        )

        if self.persist:
            save_ocr_result(document_result)

        return document_result