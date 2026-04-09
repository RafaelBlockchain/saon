import re
from .schemas import NotaryInfo


def extract_notary(segments: dict) -> NotaryInfo:
    text = segments.get("header", "")

    notaria = re.search(r"NOTAR[IÍ]A\s+(\d+)", text, re.IGNORECASE)
    ciudad = re.search(r"DE\s+([A-ZÁÉÍÓÚÑ ]+)", text)

    escritura = re.search(r"ESCRITURA\s+No\.?\s*(\d+)", text, re.IGNORECASE)

    return NotaryInfo(
        notaria=notaria.group(1) if notaria else None,
        ciudad=ciudad.group(1).strip() if ciudad else None,
        escritura_numero=escritura.group(1) if escritura else None,
    )