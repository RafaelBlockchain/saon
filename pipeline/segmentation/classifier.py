from typing import Tuple


BLOCK_RULES = {
    "header": [
        "NOTARÍA", "NOTARIA", "ESCRITURA", "REPÚBLICA", "REPUBLICA", "CÍRCULO", "CIRCULO"
    ],
    "parties": [
        "COMPARECIENTE", "COMPARECIENTES", "IDENTIFICADO", "IDENTIFICADA", "CÉDULA", "CEDULA"
    ],
    "property": [
        "INMUEBLE", "MATRICULA", "FOLIO", "DIRECCIÓN", "DIRECCION", "LINDEROS", "AREA", "ÁREA"
    ],
    "legal_history": [
        "TRADICIÓN", "TRADICION", "ADQUISICIÓN", "ADQUISICION", "ANTECEDENTE"
    ],
    "clauses": [
        "PRIMERA", "SEGUNDA", "TERCERA", "CUARTA", "QUINTA", "SEXTA", "SEPTIMA", "SÉPTIMA"
    ],
    "signatures": [
        "FIRMA", "FIRMAS", "NOTARIO", "OTORGANTE", "COMPARECIÓ", "COMPARECIO"
    ],
}


def classify_block(text: str) -> Tuple[str, float]:
    upper = text.upper()

    best_type = "body"
    best_score = 0.0

    for block_type, keywords in BLOCK_RULES.items():
        matches = sum(1 for kw in keywords if kw in upper)
        if matches > best_score:
            best_type = block_type
            best_score = float(matches)

    confidence = min(1.0, best_score / 3.0) if best_score > 0 else 0.3

    return best_type, round(confidence, 3)