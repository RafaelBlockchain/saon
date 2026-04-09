from pipeline.validation.engine import ValidationEngine
from pipeline.validation.models import ValidationResult


def test_engine_process_returns_validation_result(base_case):
    engine = ValidationEngine()
    result = engine.process(base_case)

    assert isinstance(result, ValidationResult)
    assert result.document_id == "DOC-001"
    assert result.case_id == "CASE-001"
    assert isinstance(result.is_valid, bool)
    assert isinstance(result.completeness_score, float)
    assert isinstance(result.risk_score, float)
    assert isinstance(result.escalation_required, bool)
    assert isinstance(result.issues, list)
    assert isinstance(result.metadata, dict)


def test_engine_marks_incomplete_case_as_invalid(incomplete_case):
    engine = ValidationEngine()
    result = engine.process(incomplete_case)

    assert result.is_valid is False
    assert len(result.issues) > 0
    assert result.escalation_required is True
    assert result.metadata["total_issues"] == len(result.issues)


def test_engine_detects_high_risk_flags(high_risk_case):
    engine = ValidationEngine()
    result = engine.process(high_risk_case)

    assert result.risk_score > 0
    assert any(issue.code.startswith("HIGH_RISK_") for issue in result.issues)
    assert result.escalation_required is True


def test_engine_executes_act_specific_validator(donacion_case):
    engine = ValidationEngine()
    result = engine.process(donacion_case)

    executed = result.metadata.get("validators_executed", [])
    assert "DonacionValidator" in executed


def test_engine_metadata_contains_expected_keys(base_case):
    engine = ValidationEngine()
    result = engine.process(base_case)

    metadata = result.metadata

    assert metadata["pipeline_stage"] == "validation_completed"
    assert metadata["acto"] == "compraventa"
    assert metadata["acto_supported"] is True
    assert isinstance(metadata["validators_executed"], list)
    assert isinstance(metadata["total_issues"], int)


def test_engine_marks_unknown_act_as_not_supported(base_case):
    engine = ValidationEngine()

    base_case["acto"]["principal"] = "acto_inventado"
    result = engine.process(base_case)

    assert result.metadata["acto"] == "acto_inventado"
    assert result.metadata["acto_supported"] is False
    assert isinstance(result.issues, list)


def test_engine_uses_fallback_document_and_case_ids():
    engine = ValidationEngine()

    case = {
        "acto": {"principal": "compraventa"},
        "partes": {
            "vendedores": [{"nombre": "Juan"}],
            "compradores": [{"nombre": "Ana"}],
            "otros": []
        },
        "inmueble": {
            "tipo": "apartamento",
            "matricula_tokenizada": "50N-123456"
        },
        "negocio": {
            "precio": 100000000,
            "forma_pago": "contado"
        },
        "estructura_juridica": {
            "comparecencia": "personal",
            "objeto": "Transferencia",
            "precio": "100000000",
            "forma_pago": "contado",
            "firmas": ["firma1"]
        },
        "restricciones": {}
    }

    result = engine.process(case)

    assert result.document_id == "unknown_document"
    assert result.case_id == "unknown_case"