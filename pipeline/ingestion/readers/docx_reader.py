from pathlib import Path
from typing import Optional

from docx import Document


class DOCXReader:
    @staticmethod
    def extract_text(file_path: str | Path, max_chars: int = 4000) -> str:
        file_path = Path(file_path)
        doc = Document(file_path)

        parts = []

        for p in doc.paragraphs:
            text = p.text.strip()
            if text:
                parts.append(text)

        for table in doc.tables:
            for row in table.rows:
                row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
                if row_text:
                    parts.append(row_text)

        text = "\n".join(parts).strip()
        return text[:max_chars]

    @staticmethod
    def estimate_page_count(text: str) -> int:
        if not text:
            return 1
        chars_per_page = 2500
        return max(1, (len(text) // chars_per_page) + (1 if len(text) % chars_per_page else 0))