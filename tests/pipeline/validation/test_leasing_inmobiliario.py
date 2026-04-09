from pipeline.validation.validators.acts.leasing_inmobiliario import LeasingInmobiliarioValidator


def test_leasing_inmobiliario_validator_warns_if_purchase_option_missing(base_case):
    validator = LeasingInmobiliarioValidator()
    base_case["acto"]["principal"] = "leasing_inmobiliario"

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_PURCHASE_OPTION" for issue in issues)