import re
from .schemas import PropertyInfo


def extract_property(segments: dict) -> PropertyInfo:
    text = segments.get("property", "")

    matricula = re.search(r"MATR[IÍ]CULA\s+No\.?\s*([\d\-]+)", text, re.IGNORECASE)
    direccion = re.search(r"DIRECCI[ÓO]N[:\s]*(.+)", text, re.IGNORECASE)
    area = re.search(r"[ÁA]REA[:\s]*([\d.,]+\s*m2)", text, re.IGNORECASE)

    return PropertyInfo(
        matricula=matricula.group(1) if matricula else None,
        direccion=direccion.group(1).strip() if direccion else None,
        area=area.group(1) if area else None,
        linderos=text if "LINDEROS" in text.upper() else None,
    )