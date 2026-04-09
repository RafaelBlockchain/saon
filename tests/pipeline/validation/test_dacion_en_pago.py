from pipeline.validation.validators.acts.dacion_en_pago import DacionEnPagoValidator


def test_dacion_en_pago_validator_passes_with_obligation(dacion_case):
    validator = DacionEnPagoValidator()
    issues = validator.validate(dacion_case)

    assert not any(issue.code == "MISSING_PREEXISTING_OBLIGATION" for issue in issues)


def test_dacion_en_pago_validator_detects_missing_obligation(dacion_case):
    validator = DacionEnPagoValidator()
    dacion_case["negocio"] = {}

    issues = validator.validate(dacion_case)

    assert any(issue.code == "MISSING_PREEXISTING_OBLIGATION" for issue in issues)