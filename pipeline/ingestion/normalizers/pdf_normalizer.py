from pathlib import Path

from .base import BaseNormalizer
from ..schemas import NormalizedDocument, PageArtifact
from ..enums import IngestionStatus, SourceType, OCRStrategy
from ..readers.pdf_reader import PDFReader


class PdfNormalizer(BaseNormalizer):
    @staticmethod
    def detect_embedded_text(file_path: Path) -> bool:
        return PDFReader.has_embedded_text(file_path)

    def normalize(
        self,
        file_path: Path,
        document_id: str,
        dirs: dict,
    ) -> NormalizedDocument:
        rendered = PDFReader.render_pages(file_path, dirs["pages"], dpi=300)
        text_preview = PDFReader.extract_text_preview(file_path)

        has_embedded_text = self.detect_embedded_text(file_path)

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
            source_type=SourceType.PDF_TEXT if has_embedded_text else SourceType.PDF_SCANNED,
            status=IngestionStatus.RECEIVED,
            ocr_strategy=OCRStrategy.OPTIONAL if has_embedded_text else OCRStrategy.REQUIRED,
            source_path=str(file_path),
            normalized_path=str(dirs["pages"]),
            file_size_bytes=0,
            page_count=PDFReader.page_count(file_path),
            checksum_sha256="",
            has_embedded_text=has_embedded_text,
            extracted_text_preview=text_preview,
            pages=pages,
            metadata={},
        )