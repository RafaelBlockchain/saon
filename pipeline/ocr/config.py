from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

OCR_DIR = BASE_DIR / "data" / "ocr"
OCR_MANIFESTS_DIR = BASE_DIR / "data" / "ocr_manifests"

OCR_DIR.mkdir(parents=True, exist_ok=True)
OCR_MANIFESTS_DIR.mkdir(parents=True, exist_ok=True)

OCR_CONFIG = {
    "default_language": "spa",
    "min_confidence_threshold": 55.0,
    "review_threshold": 70.0,
    "max_preview_chars": 1500,
    "preserve_layout_hints": True,
}