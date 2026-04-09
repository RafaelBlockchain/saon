from ..schemas import DocumentQuality, NormalizedDocument


class DocumentQualityScorer:
    def score(self, doc: NormalizedDocument) -> DocumentQuality:
        warnings = []

        width_ok = True
        height_ok = True
        likely_scanned = doc.source_type.value in {"pdf_scanned", "image", "tiff", "heic"}
        low_text_density = len(doc.extracted_text_preview.strip()) < 100

        for page in doc.pages:
            if page.width and page.width < 1000:
                width_ok = False
                warnings.append(f"Page {page.page_number} width may be too low.")
            if page.height and page.height < 1000:
                height_ok = False
                warnings.append(f"Page {page.page_number} height may be too low.")

        score = 1.0
        if not width_ok:
            score -= 0.15
        if not height_ok:
            score -= 0.15
        if low_text_density:
            score -= 0.10

        score = max(score, 0.0)

        return DocumentQuality(
            score=round(score, 2),
            width_ok=width_ok,
            height_ok=height_ok,
            likely_scanned=likely_scanned,
            low_text_density=low_text_density,
            warnings=warnings,
        )