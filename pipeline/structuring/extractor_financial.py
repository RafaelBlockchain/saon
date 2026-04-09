import re
from .schemas import FinancialInfo


def extract_financial(segments: dict) -> FinancialInfo:
    text = " ".join(segments.values())

    valor = re.search(r"\$\s?([\d\.,]+)", text)

    return FinancialInfo(
        valor=valor.group(1) if valor else None
    )