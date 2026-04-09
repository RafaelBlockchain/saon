import json
from .config import VALIDATION_MANIFESTS_DIR
from .schemas import ValidatedDocument


def save_validation_result(result: ValidatedDocument) -> str:
    output_path = VALIDATION_MANIFESTS_DIR / f"{result.document_id}_validation.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result.to_dict(), f, ensure_ascii=False, indent=2)

    return str(output_path)