from pipeline.validation.validators.acts.usufructo import UsufructoValidator


def test_usufructo_validator_accepts_defined_term(usufructo_case):
    validator = UsufructoValidator()
    issues = validator.validate(usufructo_case)

    assert not any(issue.code == "MISSING_USUFRUCT_TERM" for issue in issues)


def test_usufructo_validator_warns_if_term_missing(usufructo_case):
    validator = UsufructoValidator()
    usufructo_case["negocio"] = {}

    issues = validator.validate(usufructo_case)

    assert any(issue.code == "MISSING_USUFRUCT_TERM" for issue in issues)