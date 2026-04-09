from pathlib import Path

from .base import BaseNormalizer
from ..schemas import NormalizedDocument, PageArtifact
from ..enums import IngestionStatus, SourceType, OCRStrategy
from ..readers.heic_reader import HEICReader


class HeicNormalizer(BaseNormalizer):
    def normalize(
        self,
        file_path: Path,
        document_id: str,
        dirs: dict,
    ) -> NormalizedDocument:
        page_output = dirs["pages"] / "page_1.png"
        saved_path, width, height = HEICReader.convert_to_png(file_path, page_output)

        return NormalizedDocument(
            document_id=document_id,
            original_name=file_path.name,
            extension=file_path.suffix.lower(),
            mime_type="",
            source_type=SourceType.HEIC,
            status=IngestionStatus.RECEIVED,
            ocr_strategy=OCRStrategy.REQUIRED,
            source_path=str(file_path),
            normalized_path=str(page_output),
            file_size_bytes=0,
            page_count=1,
            checksum_sha256="",
            has_embedded_text=False,
            extracted_text_preview="",
            pages=[
                PageArtifact(
                    page_number=1,
                    image_path=saved_path,
                    width=width,
                    height=height,
                    dpi=300,
                )
            ],
            metadata={},
        )