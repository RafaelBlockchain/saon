import json
from pathlib import Path
from pipeline.validation.models import ValidationResult


def serialize_validation_result(result: ValidationResult) -> dict:
    return result.to_dict()


def build_validation_manifest_path(document_id: str, base_dir: str = "artifacts/validation") -> Path:
    return Path(base_dir) / f"{document_id}_validation.json"


def write_manifest(result: ValidationResult, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result.to_dict(), f, ensure_ascii=False, indent=2)