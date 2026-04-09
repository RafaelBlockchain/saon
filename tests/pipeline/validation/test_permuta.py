from pipeline.validation.validators.acts.permuta import PermutaValidator


def test_permuta_validator_accepts_defined_compensation(permuta_case):
    validator = PermutaValidator()
    issues = validator.validate(permuta_case)

    assert not any(issue.code == "UNDEFINED_BALANCING_PAYMENT" for issue in issues)


def test_permuta_validator_warns_if_compensation_is_undefined(permuta_case):
    validator = PermutaValidator()
    permuta_case["negocio"]["compensacion"] = "por_definir"

    issues = validator.validate(permuta_case)

    assert any(issue.code == "UNDEFINED_BALANCING_PAYMENT" for issue in issues)