from pipeline.validation.manifest_writer import (
    serialize_validation_result,
    build_validation_manifest_path,
)
from pipeline.validation.models import ValidationResult


def test_serialize_validation_result_returns_dict():
    result = ValidationResult(
        document_id="DOC-1",
        case_id="CASE-1",
        is_valid=True,
        completeness_score=100.0,
        risk_score=0.0,
        escalation_required=False,
        issues=[],
        metadata={}
    )

    payload = serialize_validation_result(result)

    assert isinstance(payload, dict)
    assert payload["document_id"] == "DOC-1"
    assert payload["case_id"] == "CASE-1"


def test_build_validation_manifest_path_returns_json_path():
    path = build_validation_manifest_path("DOC-123")

    assert path.name == "DOC-123_validation.json"
    assert path.suffix == ".json"