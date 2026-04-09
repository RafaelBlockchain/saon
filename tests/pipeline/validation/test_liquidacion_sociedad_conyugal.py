from pipeline.validation.validators.acts.liquidacion_sociedad_conyugal import LiquidacionSociedadConyugalValidator


def test_liquidacion_sociedad_conyugal_validator_detects_missing_allocation(base_case):
    validator = LiquidacionSociedadConyugalValidator()
    base_case["acto"]["principal"] = "liquidacion_sociedad_conyugal"
    base_case["negocio"] = {}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_ALLOCATION" for issue in issues)