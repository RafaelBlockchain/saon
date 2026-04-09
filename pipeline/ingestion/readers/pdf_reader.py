from pathlib import Path
from typing import List, Tuple

import fitz  # PyMuPDF


class PDFReader:
    @staticmethod
    def has_embedded_text(file_path: str | Path) -> bool:
        file_path = Path(file_path)
        doc = fitz.open(file_path)
        try:
            for page in doc:
                text = page.get_text("text").strip()
                if text:
                    return True
            return False
        finally:
            doc.close()

    @staticmethod
    def extract_text_preview(file_path: str | Path, max_chars: int = 2000) -> str:
        file_path = Path(file_path)
        doc = fitz.open(file_path)
        try:
            chunks = []
            for page in doc:
                text = page.get_text("text")
                if text:
                    chunks.append(text)
                if sum(len(c) for c in chunks) >= max_chars:
                    break
            return "\n".join(chunks)[:max_chars].strip()
        finally:
            doc.close()

    @staticmethod
    def render_pages(
        file_path: str | Path,
        output_dir: str | Path,
        dpi: int = 300,
    ) -> List[Tuple[int, Path, int, int]]:
        file_path = Path(file_path)
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        doc = fitz.open(file_path)
        results = []

        try:
            zoom = dpi / 72
            matrix = fitz.Matrix(zoom, zoom)

            for i, page in enumerate(doc, start=1):
                pix = page.get_pixmap(matrix=matrix, alpha=False)
                output_path = output_dir / f"page_{i}.png"
                pix.save(output_path)
                results.append((i, output_path, pix.width, pix.height))

            return results
        finally:
            doc.close()

    @staticmethod
    def page_count(file_path: str | Path) -> int:
        file_path = Path(file_path)
        doc = fitz.open(file_path)
        try:
            return len(doc)
        finally:
            doc.close()