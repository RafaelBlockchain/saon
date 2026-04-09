from pipeline.validation.validators.acts.liquidacion_sociedad_patrimonial import LiquidacionSociedadPatrimonialValidator


def test_liquidacion_sociedad_patrimonial_validator_detects_missing_allocation(base_case):
    validator = LiquidacionSociedadPatrimonialValidator()
    base_case["acto"]["principal"] = "liquidacion_sociedad_patrimonial"
    base_case["negocio"] = {}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_PATRIMONIAL_ALLOCATION" for issue in issues)