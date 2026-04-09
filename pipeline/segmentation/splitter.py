import re
from typing import List


SECTION_BREAK_PATTERNS = [
    r"\n{2,}",
    r"(?=\bPRIMERA\b)",
    r"(?=\bSEGUNDA\b)",
    r"(?=\bTERCERA\b)",
    r"(?=\bCUARTA\b)",
    r"(?=\bQUINTA\b)",
    r"(?=\bSEXTA\b)",
    r"(?=\bSÉPTIMA\b)",
    r"(?=\bSEPTIMA\b)",
    r"(?=\bOCTAVA\b)",
    r"(?=\bNOVENA\b)",
    r"(?=\bDÉCIMA\b)",
    r"(?=\bDECIMA\b)",
    r"(?=\bCOMPARECIENTE\b)",
    r"(?=\bCOMPARECIENTES\b)",
    r"(?=\bIDENTIFICADO\b)",
    r"(?=\bIDENTIFICADA\b)",
    r"(?=\bLINDEROS\b)",
    r"(?=\bTRADICIÓN\b)",
    r"(?=\bTRADICION\b)",
    r"(?=\bNOTARÍA\b)",
    r"(?=\bNOTARIA\b)",
    r"(?=\bFIRMA\b)",
    r"(?=\bFIRMAS\b)",
]


def split_text_into_blocks(text: str) -> List[str]:
    if not text or not text.strip():
        return []

    normalized = text.strip()

    pattern = "|".join(SECTION_BREAK_PATTERNS)
    chunks = re.split(pattern, normalized, flags=re.IGNORECASE)

    cleaned = [chunk.strip() for chunk in chunks if chunk and chunk.strip()]

    return cleaned