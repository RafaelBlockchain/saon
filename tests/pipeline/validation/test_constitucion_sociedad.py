from pipeline.validation.validators.acts.constitucion_sociedad import ConstitucionSociedadValidator


def test_constitucion_sociedad_validator_detects_missing_capital(base_case):
    validator = ConstitucionSociedadValidator()
    base_case["acto"]["principal"] = "constitucion_sociedad"
    base_case["partes"]["otros"] = [{"nombre": "Socio 1"}]
    base_case["negocio"] = {}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_SHARE_CAPITAL" for issue in issues)