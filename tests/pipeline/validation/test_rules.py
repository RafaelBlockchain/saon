from pipeline.validation.rules import (
    REQUIRED_FIELDS_BY_ACTO,
    HIGH_RISK_FLAGS,
    DEFAULT_SEVERITY_WEIGHTS,
    SUPPORTED_ACTS,
)


def test_required_fields_contains_core_acts():
    assert "compraventa" in REQUIRED_FIELDS_BY_ACTO
    assert "hipoteca" in REQUIRED_FIELDS_BY_ACTO
    assert "sucesion" in REQUIRED_FIELDS_BY_ACTO


def test_supported_acts_is_not_empty():
    assert len(SUPPORTED_ACTS) > 0
    assert "donacion" in SUPPORTED_ACTS
    assert "testamento" in SUPPORTED_ACTS


def test_high_risk_flags_contains_expected_items():
    assert "hipoteca" in HIGH_RISK_FLAGS
    assert "embargos" in HIGH_RISK_FLAGS


def test_default_severity_weights_contains_expected_levels():
    assert DEFAULT_SEVERITY_WEIGHTS["error"] > DEFAULT_SEVERITY_WEIGHTS["warning"]
    assert DEFAULT_SEVERITY_WEIGHTS["warning"] > DEFAULT_SEVERITY_WEIGHTS["info"]