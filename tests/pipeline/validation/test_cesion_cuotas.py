from pipeline.validation.validators.acts.cesion_cuotas import CesionCuotasValidator


def test_cesion_cuotas_validator_detects_missing_company(base_case):
    validator = CesionCuotasValidator()
    base_case["acto"]["principal"] = "cesion_cuotas"
    base_case["negocio"] = {"cuotas_cedidas": "20%"}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_COMPANY_REFERENCE" for issue in issues)