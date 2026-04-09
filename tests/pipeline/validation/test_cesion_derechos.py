from pipeline.validation.validators.acts.cesion_derechos import CesionDerechosValidator


def test_cesion_derechos_validator_accepts_valid_case(cesion_derechos_case):
    validator = CesionDerechosValidator()
    issues = validator.validate(cesion_derechos_case)

    assert not any(issue.code == "MISSING_ASSIGNED_RIGHT" for issue in issues)


def test_cesion_derechos_validator_detects_missing_right(cesion_derechos_case):
    validator = CesionDerechosValidator()
    cesion_derechos_case["negocio"] = {"titulo_origen": "X"}

    issues = validator.validate(cesion_derechos_case)

    assert any(issue.code == "MISSING_ASSIGNED_RIGHT" for issue in issues)