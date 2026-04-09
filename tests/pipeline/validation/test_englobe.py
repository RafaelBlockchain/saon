from pipeline.validation.validators.acts.englobe import EnglobeValidator


def test_englobe_validator_accepts_valid_case(englobe_case):
    validator = EnglobeValidator()
    issues = validator.validate(englobe_case)

    assert not any(issue.code == "MISSING_SOURCE_PROPERTIES" for issue in issues)


def test_englobe_validator_detects_missing_source_properties(englobe_case):
    validator = EnglobeValidator()
    englobe_case["inmueble"]["predios_origen"] = []

    issues = validator.validate(englobe_case)

    assert any(issue.code == "MISSING_SOURCE_PROPERTIES" for issue in issues)