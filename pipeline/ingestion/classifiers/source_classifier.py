from pathlib import Path

from ..enums import SourceType


def detect_source_type(
    file_path: Path,
    mime_type: str,
    has_embedded_text: bool = False,
) -> SourceType:
    ext = file_path.suffix.lower()

    if ext == ".pdf":
        return SourceType.PDF_TEXT if has_embedded_text else SourceType.PDF_SCANNED

    if ext == ".docx":
        return SourceType.DOCX

    if ext in {".tif", ".tiff"}:
        return SourceType.TIFF

    if ext == ".heic":
        return SourceType.HEIC

    if ext in {".jpg", ".jpeg", ".png", ".webp"}:
        return SourceType.IMAGE

    return SourceType.UNKNOWN