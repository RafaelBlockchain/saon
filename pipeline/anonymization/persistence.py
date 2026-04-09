import json
from .config import ANONYMIZATION_MANIFESTS_DIR
from .schemas import AnonymizedDocument


def save_anonymized_document(result: AnonymizedDocument) -> str:
    output_path = ANONYMIZATION_MANIFESTS_DIR / f"{result.document_id}_anonymized.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result.to_dict(), f, ensure_ascii=False, indent=2)

    return str(output_path)