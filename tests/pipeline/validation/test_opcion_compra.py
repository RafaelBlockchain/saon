from pipeline.validation.validators.acts.opcion_compra import OpcionCompraValidator


def test_opcion_compra_validator_warns_if_price_and_term_missing(base_case):
    validator = OpcionCompraValidator()
    base_case["acto"]["principal"] = "opcion_compra"
    base_case["negocio"] = {}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_OPTION_PRICE" for issue in issues)
    assert any(issue.code == "MISSING_OPTION_TERM" for issue in issues)