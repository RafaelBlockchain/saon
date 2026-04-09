from pipeline.validation.validators.acts.hipoteca import HipotecaValidator


def test_hipoteca_validator_detects_missing_secured_obligation(base_case):
    validator = HipotecaValidator()
    base_case["acto"]["principal"] = "hipoteca"
    base_case["negocio"] = {}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_SECURED_OBLIGATION" for issue in issues)