import pytest

from pipeline.validation.models import ValidationIssue, ValidationResult


def test_validation_issue_accepts_valid_severity():
    issue = ValidationIssue(
        code="X1",
        severity="warning",
        message="msg",
        field="a"
    )

    assert issue.severity == "warning"


def test_validation_issue_rejects_invalid_severity():
    with pytest.raises(ValueError):
        ValidationIssue(
            code="X1",
            severity="critical",
            message="msg",
            field="a"
        )


def test_validation_issue_rejects_negative_weight():
    with pytest.raises(ValueError):
        ValidationIssue(
            code="X1",
            severity="warning",
            message="msg",
            field="a",
            weight=-1
        )


def test_validation_result_rounds_scores():
    result = ValidationResult(
        document_id="DOC",
        case_id="CASE",
        is_valid=True,
        completeness_score=99.999,
        risk_score=14.567,
        escalation_required=False
    )

    assert result.completeness_score == 100.0
    assert result.risk_score == 14.57