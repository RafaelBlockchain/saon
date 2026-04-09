from pipeline.validation.validators.parties import PartiesValidator


def test_parties_validator_accepts_valid_compraventa(base_case):
    validator = PartiesValidator()
    issues = validator.validate(base_case)

    assert issues == []


def test_parties_validator_detects_missing_seller(incomplete_case):
    validator = PartiesValidator()
    issues = validator.validate(incomplete_case)

    assert any(issue.code == "NO_SELLER" for issue in issues)


def test_parties_validator_detects_missing_buyer(incomplete_case):
    validator = PartiesValidator()
    issues = validator.validate(incomplete_case)

    assert any(issue.code == "NO_BUYER" for issue in issues)