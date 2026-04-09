import re
from .schemas import DatesInfo


def extract_dates(segments: dict) -> DatesInfo:
    text = segments.get("header", "")

    fecha = re.search(r"(\d{1,2}\s+DE\s+[A-Z]+\s+DE\s+\d{4})", text, re.IGNORECASE)

    return DatesInfo(
        fecha_documento=fecha.group(1) if fecha else None
    )