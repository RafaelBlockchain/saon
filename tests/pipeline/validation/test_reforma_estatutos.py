from pipeline.validation.validators.acts.reforma_estatutos import ReformaEstatutosValidator


def test_reforma_estatutos_validator_detects_missing_amendment(base_case):
    validator = ReformaEstatutosValidator()
    base_case["acto"]["principal"] = "reforma_estatutos"
    base_case["negocio"] = {"sociedad_objeto": "Mi SAS"}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_STATUTORY_AMENDMENT" for issue in issues)