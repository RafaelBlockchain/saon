from dataclasses import dataclass, field, asdict
from typing import Optional, List, Dict, Any

from .enums import IngestionStatus, SourceType, OCRStrategy


# =========================
# PAGE ARTIFACTS
# =========================

@dataclass
class PageArtifact:
    page_number: int
    image_path: str
    width: Optional[int] = None
    height: Optional[int] = None
    dpi: Optional[int] = None
    preprocessed_path: Optional[str] = None
    original_source_ref: Optional[str] = None


# =========================
# CLASSIFICATION
# =========================

@dataclass
class DocumentClassification:
    document_type: str
    category: str
    confidence: float
    matched_rules: List[str] = field(default_factory=list)
    registry_match: Optional[str] = None


# =========================
# QUALITY
# =========================

@dataclass
class DocumentQuality:
    score: float
    width_ok: bool
    height_ok: bool
    likely_scanned: bool
    low_text_density: bool
    warnings: List[str] = field(default_factory=list)


# =========================
# NORMALIZED INPUT DOCUMENT
# =========================

@dataclass
class NormalizedDocument:
    document_id: str
    original_name: str
    extension: str
    mime_type: str
    source_type: SourceType
    status: IngestionStatus
    ocr_strategy: OCRStrategy
    source_path: str
    normalized_path: str
    file_size_bytes: int
    page_count: int
    checksum_sha256: str
    has_embedded_text: bool = False
    extracted_text_preview: str = ""
    pages: List[PageArtifact] = field(default_factory=list)
    classification: Optional[DocumentClassification] = None
    quality: Optional[DocumentQuality] = None
    warnings: List[str] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)