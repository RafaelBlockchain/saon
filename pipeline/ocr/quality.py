from typing import List, Tuple

from .config import OCR_CONFIG
from .schemas import OCRPageResult


class OCRQualityScorer:
    def score(self, pages: List[OCRPageResult], full_text: str) -> Tuple[float, bool]:
        if not pages:
            return 0.0, True

        valid_pages = [p for p in pages if p.metadata.get("status") != "error"]

        if not valid_pages:
            return 0.0, True

        avg_confidence = sum(p.confidence for p in valid_pages) / len(valid_pages)

        score = 1.0
        warnings = []

        if avg_confidence < OCR_CONFIG["min_confidence_threshold"]:
            score -= 0.4
            warnings.append("Confianza OCR baja")

        elif avg_confidence < OCR_CONFIG["review_threshold"]:
            score -= 0.2
            warnings.append("OCR aceptable pero requiere revisión")

        if len(full_text.strip()) < 50:
            score -= 0.2
            warnings.append("Texto OCR demasiado corto")

        review_required = (
            avg_confidence < OCR_CONFIG["review_threshold"] or score < 0.75
        )

        return round(avg_confidence, 3), review_required