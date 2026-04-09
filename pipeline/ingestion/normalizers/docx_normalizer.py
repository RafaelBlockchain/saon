from pathlib import Path
from PIL import Image, ImageDraw

from .base import BaseNormalizer
from ..schemas import NormalizedDocument, PageArtifact
from ..enums import IngestionStatus, SourceType, OCRStrategy
from ..readers.docx_reader import DOCXReader


class DocxNormalizer(BaseNormalizer):
    def normalize(
        self,
        file_path: Path,
        document_id: str,
        dirs: dict,
    ) -> NormalizedDocument:
        text_preview = DOCXReader.extract_text(file_path)
        estimated_pages = DOCXReader.estimate_page_count(text_preview)

        pages = []

        # Placeholder visual render for traceability
        for i in range(1, estimated_pages + 1):
            output_path = dirs["pages"] / f"page_{i}.png"
            self._render_placeholder_page(output_path, file_path.name, i, estimated_pages)

            pages.append(
                PageArtifact(
                    page_number=i,
                    image_path=str(output_path),
                    width=2480,
                    height=3508,
                    dpi=300,
                )
            )

        return NormalizedDocument(
            document_id=document_id,
            original_name=file_path.name,
            extension=file_path.suffix.lower(),
            mime_type="",
            source_type=SourceType.DOCX,
            status=IngestionStatus.RECEIVED,
            ocr_strategy=OCRStrategy.NOT_REQUIRED,
            source_path=str(file_path),
            normalized_path=str(dirs["pages"]),
            file_size_bytes=0,
            page_count=estimated_pages,
            checksum_sha256="",
            has_embedded_text=True,
            extracted_text_preview=text_preview,
            pages=pages,
            metadata={
                "render_strategy": "placeholder_visual_pages",
                "warning": "DOCX visual rendering is placeholder-only in this version."
            },
        )

    def _render_placeholder_page(
        self,
        output_path: Path,
        filename: str,
        page_number: int,
        total_pages: int,
    ) -> None:
        img = Image.new("RGB", (2480, 3508), "white")
        draw = ImageDraw.Draw(img)

        lines = [
            "SAON - DOCX PLACEHOLDER PAGE",
            f"Source: {filename}",
            f"Page: {page_number}/{total_pages}",
            "",
            "This page is a visual placeholder for ingestion traceability.",
            "Use LibreOffice/docx2pdf for production-grade DOCX rendering.",
        ]

        y = 200
        for line in lines:
            draw.text((200, y), line, fill="black")
            y += 80

        img.save(output_path, format="PNG")