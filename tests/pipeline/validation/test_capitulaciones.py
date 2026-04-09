from pipeline.validation.validators.acts.capitulaciones import CapitulacionesValidator


def test_capitulaciones_validator_detects_missing_regime(base_case):
    validator = CapitulacionesValidator()
    base_case["acto"]["principal"] = "capitulaciones"
    base_case["estructura_juridica"]["objeto"] = ""

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_MARITAL_REGIME_TERMS" for issue in issues)