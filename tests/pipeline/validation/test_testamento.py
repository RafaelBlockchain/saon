from pipeline.validation.validators.acts.testamento import TestamentoValidator


def test_testamento_validator_detects_missing_testator(base_case):
    validator = TestamentoValidator()
    base_case["acto"]["principal"] = "testamento"
    base_case["partes"]["otros"] = []

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_TESTATOR" for issue in issues)