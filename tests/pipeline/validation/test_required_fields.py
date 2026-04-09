from pipeline.validation.validators.required_fields import RequiredFieldsValidator


def test_required_fields_validator_returns_no_errors_for_complete_case(base_case):
    validator = RequiredFieldsValidator()
    issues = validator.validate(base_case)

    assert issues == []


def test_required_fields_validator_detects_missing_fields(incomplete_case):
    validator = RequiredFieldsValidator()
    issues = validator.validate(incomplete_case)

    assert len(issues) > 0
    assert any(issue.code == "MISSING_REQUIRED_FIELD" for issue in issues)