from pipeline.validation.validators.acts.nuda_propiedad import NudaPropiedadValidator


def test_nuda_propiedad_validator_warns_if_usufruct_missing(base_case):
    validator = NudaPropiedadValidator()
    base_case["acto"]["principal"] = "nuda_propiedad"

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_USUFRUCT_CONTEXT" for issue in issues)