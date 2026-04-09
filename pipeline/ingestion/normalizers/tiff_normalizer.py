from pathlib import Path

from .base import BaseNormalizer
from ..schemas import NormalizedDocument, PageArtifact
from ..enums import IngestionStatus, SourceType, OCRStrategy
from ..readers.tiff_reader import TIFFReader


class TiffNormalizer(BaseNormalizer):
    def normalize(
        self,
        file_path: Path,
        document_id: str,
        dirs: dict,
    ) -> NormalizedDocument:
        rendered = TIFFReader.extract_frames(file_path, dirs["pages"])

        pages = []
        for page_number, output_path, width, height in rendered:
            pages.append(
                PageArtifact(
                    page_number=page_number,
                    image_path=str(output_path),
                    width=width,
                    height=height,
                    dpi=300,
                )
            )

        return NormalizedDocument(
            document_id=document_id,
            original_name=file_path.name,
            extension=file_path.suffix.lower(),
            mime_type="",
            source_type=SourceType.TIFF,
            status=IngestionStatus.RECEIVED,
            ocr_strategy=OCRStrategy.REQUIRED,
            source_path=str(file_path),
            normalized_path=str(dirs["pages"]),
            file_size_bytes=0,
            page_count=len(pages),
            checksum_sha256="",
            has_embedded_text=False,
            extracted_text_preview="",
            pages=pages,
            metadata={},
        )