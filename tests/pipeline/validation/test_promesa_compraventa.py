from pipeline.validation.validators.acts.promesa_compraventa import PromesaCompraventaValidator


def test_promesa_compraventa_validator_detects_missing_price(base_case):
    validator = PromesaCompraventaValidator()
    base_case["acto"]["principal"] = "promesa_compraventa"
    base_case["negocio"] = {}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_PROMISE_PRICE" for issue in issues)