import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
STRUCTURED_DIR = BASE_DIR / "data" / "structured"

STRUCTURED_DIR.mkdir(parents=True, exist_ok=True)


def save_structured_document(result):
    output_path = STRUCTURED_DIR / f"{result.document_id}_structured.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result.to_dict(), f, ensure_ascii=False, indent=2)

    return str(output_path)