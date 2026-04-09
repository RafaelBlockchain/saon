class IngestionError(Exception):
    """Base exception for ingestion module."""


class ValidationError(IngestionError):
    """Raised when a document fails validation."""


class UnsupportedFileTypeError(ValidationError):
    """Raised when file extension or mime type is not supported."""


class CorruptedDocumentError(ValidationError):
    """Raised when a file is unreadable or corrupted."""


class NormalizationError(IngestionError):
    """Raised when normalization fails."""


class ManifestError(IngestionError):
    """Raised when manifest serialization/persistence fails."""