from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

SEGMENTATION_DIR = BASE_DIR / "data" / "segmentation"
SEGMENTATION_MANIFESTS_DIR = BASE_DIR / "data" / "segmentation_manifests"

SEGMENTATION_DIR.mkdir(parents=True, exist_ok=True)
SEGMENTATION_MANIFESTS_DIR.mkdir(parents=True, exist_ok=True)