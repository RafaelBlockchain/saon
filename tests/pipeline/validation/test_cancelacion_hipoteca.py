from pipeline.validation.validators.acts.cancelacion_hipoteca import CancelacionHipotecaValidator


def test_cancelacion_hipoteca_validator_accepts_reference(cancelacion_hipoteca_case):
    validator = CancelacionHipotecaValidator()
    issues = validator.validate(cancelacion_hipoteca_case)

    assert not any(issue.code == "MISSING_ORIGINAL_MORTGAGE_REFERENCE" for issue in issues)


def test_cancelacion_hipoteca_validator_warns_if_no_discharge_support(cancelacion_hipoteca_case):
    validator = CancelacionHipotecaValidator()
    cancelacion_hipoteca_case["negocio"] = {
        "hipoteca_origen": "Escritura 1234"
    }

    issues = validator.validate(cancelacion_hipoteca_case)

    assert any(issue.code == "MISSING_DISCHARGE_SUPPORT" for issue in issues)