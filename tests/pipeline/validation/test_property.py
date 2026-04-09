from pipeline.validation.validators.property import PropertyValidator


def test_property_validator_accepts_valid_case(base_case):
    validator = PropertyValidator()
    issues = validator.validate(base_case)

    assert issues == []


def test_property_validator_detects_missing_property_type(incomplete_case):
    validator = PropertyValidator()
    issues = validator.validate(incomplete_case)

    assert any(issue.code == "NO_PROPERTY_TYPE" for issue in issues)


def test_property_validator_detects_missing_matricula(incomplete_case):
    validator = PropertyValidator()
    issues = validator.validate(incomplete_case)

    assert any(issue.code == "NO_MATRICULA" for issue in issues)