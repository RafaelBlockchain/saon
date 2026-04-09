from pipeline.validation.validators.business import BusinessRulesValidator


def test_business_validator_accepts_valid_case(base_case):
    validator = BusinessRulesValidator()
    issues = validator.validate(base_case)

    assert issues == []


def test_business_validator_detects_missing_price(incomplete_case):
    validator = BusinessRulesValidator()
    issues = validator.validate(incomplete_case)

    assert any(issue.code == "NO_PRICE" for issue in issues)


def test_business_validator_warns_undefined_payment(incomplete_case):
    validator = BusinessRulesValidator()
    issues = validator.validate(incomplete_case)

    assert any(issue.code == "PAYMENT_UNDEFINED" for issue in issues)