from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

ANONYMIZATION_DIR = BASE_DIR / "data" / "anonymization"
ANONYMIZATION_MANIFESTS_DIR = BASE_DIR / "data" / "anonymization_manifests"

ANONYMIZATION_DIR.mkdir(parents=True, exist_ok=True)
ANONYMIZATION_MANIFESTS_DIR.mkdir(parents=True, exist_ok=True)

ANONYMIZATION_CONFIG = {
    "mask_names": True,
    "mask_id_numbers": True,
    "mask_emails": True,
    "mask_phones": True,
    "mask_addresses": False,  # opcional por ahora
}