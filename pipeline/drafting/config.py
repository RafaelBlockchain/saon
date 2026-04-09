from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DRAFTING_DIR = BASE_DIR / "pipeline" / "drafting"
DRAFTING_MANIFESTS_DIR = BASE_DIR / "data" / "drafting_manifests"

CLAUSES_DIR = DRAFTING_DIR / "clauses"
PARTIALS_DIR = DRAFTING_DIR / "partials"

DRAFTING_MANIFESTS_DIR.mkdir(parents=True, exist_ok=True)

DRAFTING_CONFIG = {
    "default_draft_type": "draft_minuta_base",
}