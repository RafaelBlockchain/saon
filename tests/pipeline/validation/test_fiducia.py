from pipeline.validation.validators.acts.fiducia import FiduciaValidator


def test_fiducia_validator_detects_missing_assets(base_case):
    validator = FiduciaValidator()
    base_case["acto"]["principal"] = "fiducia"
    base_case["negocio"] = {}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_TRUST_ASSETS" for issue in issues)