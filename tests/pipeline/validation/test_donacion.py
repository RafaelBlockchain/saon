from pipeline.validation.validators.acts.donacion import DonacionValidator


def test_donacion_validator_accepts_zero_price(donacion_case):
    validator = DonacionValidator()
    issues = validator.validate(donacion_case)

    assert not any(issue.code == "DONATION_WITH_PRICE" for issue in issues)


def test_donacion_validator_warns_if_price_exists(donacion_case):
    validator = DonacionValidator()
    donacion_case["negocio"]["precio"] = 100000

    issues = validator.validate(donacion_case)

    assert any(issue.code == "DONATION_WITH_PRICE" for issue in issues)