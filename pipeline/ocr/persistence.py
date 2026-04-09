import json
from pathlib import Path

from .config import OCR_MANIFESTS_DIR
from .schemas import OCRDocumentResult


def save_ocr_result(result: OCRDocumentResult) -> str:
    OCR_MANIFESTS_DIR.mkdir(parents=True, exist_ok=True)

    output_path = OCR_MANIFESTS_DIR / f"{result.document_id}_ocr.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result.to_dict(), f, ensure_ascii=False, indent=2)

    return str(output_path)