import sys
from pathlib import Path

import pytest


# -------------------------------------------------------------------
# Project root
# -------------------------------------------------------------------
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


# -------------------------------------------------------------------
# Common paths
# -------------------------------------------------------------------
@pytest.fixture(scope="session")
def project_root() -> Path:
    return ROOT


@pytest.fixture(scope="session")
def tests_root() -> Path:
    return ROOT / "tests"


@pytest.fixture(scope="session")
def data_root() -> Path:
    return ROOT / "data"


@pytest.fixture
def temp_case_dir(tmp_path: Path) -> Path:
    """
    Temporary working directory for a single synthetic case.
    """
    case_dir = tmp_path / "case_test_001"
    case_dir.mkdir(parents=True, exist_ok=True)
    return case_dir


@pytest.fixture
def sample_case_id() -> str:
    return "case_test_001"


@pytest.fixture
def sample_text() -> str:
    return (
        "ESCRITURA PÚBLICA NÚMERO 123. "
        "En la ciudad de Bogotá, comparecen las partes para celebrar contrato."
    )


@pytest.fixture
def sample_structured_case() -> dict:
    return {
        "case_id": "case_test_001",
        "acto": "compraventa",
        "partes": [
            {"rol": "vendedor", "nombre": "Juan Pérez"},
            {"rol": "comprador", "nombre": "María Gómez"},
        ],
        "inmueble": {
            "matricula": "50C-123456",
            "direccion": "Calle 123 #45-67",
        },
        "documentos": [],
    }


@pytest.fixture
def sample_validation_result() -> dict:
    return {
        "valid": True,
        "score": 0.95,
        "errors": [],
        "warnings": [],
    }