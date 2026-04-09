from pipeline.validation.validators.acts.aclaracion_correccion import AclaracionCorreccionValidator


def test_aclaracion_correccion_validator_detects_missing_source_instrument(base_case):
    validator = AclaracionCorreccionValidator()
    base_case["acto"]["principal"] = "aclaracion_correccion"
    base_case["negocio"] = {}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_SOURCE_INSTRUMENT" for issue in issues)