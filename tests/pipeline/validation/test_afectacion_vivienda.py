from pipeline.validation.validators.acts.afectacion_vivienda import AfectacionViviendaValidator


def test_afectacion_vivienda_validator_accepts_family_context(afectacion_vivienda_case):
    validator = AfectacionViviendaValidator()
    issues = validator.validate(afectacion_vivienda_case)

    assert not any(issue.code == "MISSING_SPOUSE_OR_FAMILY_CONTEXT" for issue in issues)


def test_afectacion_vivienda_validator_warns_if_no_family_context(afectacion_vivienda_case):
    validator = AfectacionViviendaValidator()
    afectacion_vivienda_case["partes"]["otros"] = []
    afectacion_vivienda_case["partes"]["compradores"] = []

    issues = validator.validate(afectacion_vivienda_case)

    assert any(issue.code == "MISSING_SPOUSE_OR_FAMILY_CONTEXT" for issue in issues)