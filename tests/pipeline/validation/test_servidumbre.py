from pipeline.validation.validators.acts.servidumbre import ServidumbreValidator


def test_servidumbre_validator_detects_missing_properties(base_case):
    validator = ServidumbreValidator()
    base_case["acto"]["principal"] = "servidumbre"
    base_case["inmueble"] = {}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_DOMINANT_PROPERTY" for issue in issues)
    assert any(issue.code == "MISSING_SERVIENT_PROPERTY" for issue in issues)