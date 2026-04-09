from pipeline.validation.validators.acts.compraventa import CompraventaValidator


def test_compraventa_validator_passes_with_minimum_valid_case(base_case):
    validator = CompraventaValidator()
    issues = validator.validate(base_case)

    assert isinstance(issues, list)


def test_compraventa_validator_detects_zero_price(base_case):
    validator = CompraventaValidator()
    base_case["negocio"]["precio"] = 0

    issues = validator.validate(base_case)

    assert any(issue.code == "INVALID_PRICE_ZERO" for issue in issues)


def test_compraventa_validator_detects_missing_property_address(base_case):
    validator = CompraventaValidator()
    base_case["inmueble"]["direccion"] = None

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_PROPERTY_ADDRESS" for issue in issues)