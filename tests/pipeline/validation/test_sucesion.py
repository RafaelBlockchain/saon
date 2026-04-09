from pipeline.validation.validators.acts.sucesion import SucesionValidator


def test_sucesion_validator_detects_missing_heirs(base_case):
    validator = SucesionValidator()
    base_case["acto"]["principal"] = "sucesion"
    base_case["partes"]["otros"] = []

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_HEIRS_OR_PARTIES" for issue in issues)