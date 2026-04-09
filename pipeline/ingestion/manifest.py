import json
from pathlib import Path

from .exceptions import ManifestError
from .schemas import NormalizedDocument


def save_manifest(doc: NormalizedDocument, output_path: str | Path) -> None:
    output_path = Path(output_path)
    try:
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(doc.to_dict(), f, ensure_ascii=False, indent=2, default=str)
    except Exception as e:
        raise ManifestError(f"Failed to save manifest: {e}") from e