from pathlib import Path
from ..config import BASE_STORAGE_DIR


def ensure_document_dirs(document_id: str) -> dict:
    base = BASE_STORAGE_DIR / document_id
    raw = base / "raw"
    normalized = base / "normalized"
    pages = base / "pages"
    preprocessed = base / "preprocessed"

    for p in [base, raw, normalized, pages, preprocessed]:
        p.mkdir(parents=True, exist_ok=True)

    return {
        "base": base,
        "raw": raw,
        "normalized": normalized,
        "pages": pages,
        "preprocessed": preprocessed,
        "manifest": base / "manifest.json",
    }