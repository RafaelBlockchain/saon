import re
from typing import List
from .schemas import Party


def extract_parties(segments: dict) -> List[Party]:
    text = " ".join(segments.values())

    pattern = r"([A-ZÁÉÍÓÚÑ ]+),?\s+IDENTIFICADO(?:A)?\s+CON\s+C[ÉE]DULA\s+No\.?\s*(\d+)"
    matches = re.findall(pattern, text, re.IGNORECASE)

    parties = []

    for name, id_number in matches:
        parties.append(
            Party(
                name=name.strip(),
                id_number=id_number,
                role="compareciente",
            )
        )

    return parties