from enum import Enum


class IngestionStatus(str, Enum):
    RECEIVED = "RECEIVED"
    VALIDATED = "VALIDATED"
    NORMALIZED = "NORMALIZED"
    PREPROCESSED = "PREPROCESSED"
    INGESTED = "INGESTED"
    FAILED = "FAILED"


class SourceType(str, Enum):
    PDF_TEXT = "pdf_text"
    PDF_SCANNED = "pdf_scanned"
    IMAGE = "image"
    DOCX = "docx"
    TIFF = "tiff"
    HEIC = "heic"
    UNKNOWN = "unknown"


class OCRStrategy(str, Enum):
    NOT_REQUIRED = "not_required"
    OPTIONAL = "optional"
    REQUIRED = "required"