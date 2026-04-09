from pipeline.validation.validators.acts.reglamento_propiedad_horizontal import ReglamentoPropiedadHorizontalValidator


def test_reglamento_propiedad_horizontal_validator_detects_missing_units(base_case):
    validator = ReglamentoPropiedadHorizontalValidator()
    base_case["acto"]["principal"] = "reglamento_propiedad_horizontal"
    base_case["inmueble"] = {"matricula_tokenizada": "50N-123"}

    issues = validator.validate(base_case)

    assert any(issue.code == "MISSING_PRIVATE_UNITS" for issue in issues)