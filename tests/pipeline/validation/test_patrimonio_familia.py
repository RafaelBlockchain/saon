from pipeline.validation.validators.acts.patrimonio_familia import PatrimonioFamiliaValidator


def test_patrimonio_familia_validator_accepts_beneficiaries(patrimonio_familia_case):
    validator = PatrimonioFamiliaValidator()
    issues = validator.validate(patrimonio_familia_case)

    assert not any(issue.code == "MISSING_FAMILY_BENEFICIARIES" for issue in issues)


def test_patrimonio_familia_validator_detects_missing_beneficiaries(patrimonio_familia_case):
    validator = PatrimonioFamiliaValidator()
    patrimonio_familia_case["partes"]["otros"] = []

    issues = validator.validate(patrimonio_familia_case)

    assert any(issue.code == "MISSING_FAMILY_BENEFICIARIES" for issue in issues)