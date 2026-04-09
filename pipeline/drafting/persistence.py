import json

from .config import DRAFTING_MANIFESTS_DIR
from .schemas import DraftDocument


def save_draft_document(result: DraftDocument) -> str:
    output_path = DRAFTING_MANIFESTS_DIR / f"{result.document_id}_{result.draft_type}.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result.to_dict(), f, ensure_ascii=False, indent=2)

    return str(output_path)