from pipeline.validation.validators.acts.poder import PoderValidator


def test_poder_validator_detects_missing_faculties(base_case):
    validator = PoderValidator()
    base_case["acto"]["principal"] = "poder"
    base_case["negocio"] = {}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_GRANTED_POWERS" for issue in issues)