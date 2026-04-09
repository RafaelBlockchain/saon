import mimetypes
from pathlib import Path


def detect_mime_type(file_path: Path) -> str:
    mime_type, _ = mimetypes.guess_type(str(file_path))
    return mime_type or "application/octet-stream"


def get_extension(file_path: Path) -> str:
    return file_path.suffix.lower()