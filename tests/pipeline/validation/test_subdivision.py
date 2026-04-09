from pipeline.validation.validators.acts.subdivision import SubdivisionValidator


def test_subdivision_validator_accepts_resulting_plots(subdivision_case):
    validator = SubdivisionValidator()
    issues = validator.validate(subdivision_case)

    assert not any(issue.code == "MISSING_RESULTING_PLOTS" for issue in issues)


def test_subdivision_validator_detects_missing_resulting_plots(subdivision_case):
    validator = SubdivisionValidator()
    subdivision_case["inmueble"]["predios_resultantes"] = []

    issues = validator.validate(subdivision_case)

    assert any(issue.code == "MISSING_RESULTING_PLOTS" for issue in issues)