from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

VALIDATION_DIR = BASE_DIR / "data" / "validation"
VALIDATION_MANIFESTS_DIR = BASE_DIR / "data" / "validation_manifests"

VALIDATION_DIR.mkdir(parents=True, exist_ok=True)
VALIDATION_MANIFESTS_DIR.mkdir(parents=True, exist_ok=True)

VALIDATION_CONFIG = {
    "minimum_valid_score": 0.70,
    "review_score_threshold": 0.85,
}