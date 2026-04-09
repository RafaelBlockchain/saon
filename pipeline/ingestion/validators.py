from pathlib import Path

from .constants import ALLOWED_EXTENSIONS, ALLOWED_MIME_TYPES, MAX_FILE_SIZE_MB
from .exceptions import ValidationError, UnsupportedFileTypeError
from .utils.mime import detect_mime_type, get_extension


def validate_document(file_path: str | Path) -> Path:
    path = Path(file_path)

    if not path.exists():
        raise ValidationError(f"File does not exist: {path}")

    if not path.is_file():
        raise ValidationError(f"Path is not a file: {path}")

    if path.stat().st_size == 0:
        raise ValidationError("Uploaded file is empty.")

    extension = get_extension(path)
    if extension not in ALLOWED_EXTENSIONS:
        raise UnsupportedFileTypeError(f"Unsupported extension: {extension}")

    mime_type = detect_mime_type(path)
    if mime_type not in ALLOWED_MIME_TYPES:
        raise UnsupportedFileTypeError(f"Unsupported mime type: {mime_type}")

    max_bytes = MAX_FILE_SIZE_MB * 1024 * 1024
    if path.stat().st_size > max_bytes:
        raise ValidationError(
            f"File exceeds max allowed size of {MAX_FILE_SIZE_MB} MB."
        )

    return path