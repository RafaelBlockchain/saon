import json
from pathlib import Path

from .config import SEGMENTATION_MANIFESTS_DIR
from .schemas import SegmentedDocument


def save_segmented_document(result: SegmentedDocument) -> str:
    SEGMENTATION_MANIFESTS_DIR.mkdir(parents=True, exist_ok=True)

    output_path = SEGMENTATION_MANIFESTS_DIR / f"{result.document_id}_segmentation.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result.to_dict(), f, ensure_ascii=False, indent=2)

    return str(output_path)