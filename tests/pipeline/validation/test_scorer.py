from pipeline.validation.scorer import ValidationScorer
from pipeline.validation.models import ValidationIssue


def test_calculate_completeness_returns_percentage(base_case):
    scorer = ValidationScorer()
    score = scorer.calculate_completeness(base_case)

    assert isinstance(score, float)
    assert score > 0
    assert score <= 100


def test_calculate_completeness_is_lower_for_incomplete_case(incomplete_case, base_case):
    scorer = ValidationScorer()

    incomplete_score = scorer.calculate_completeness(incomplete_case)
    complete_score = scorer.calculate_completeness(base_case)

    assert incomplete_score < complete_score


def test_calculate_risk_uses_issue_weights():
    scorer = ValidationScorer()

    issues = [
        ValidationIssue(code="X1", severity="warning", message="msg", field="a", weight=10.0),
        ValidationIssue(code="X2", severity="error", message="msg", field="b", weight=25.0),
    ]

    risk = scorer.calculate_risk(issues)

    assert risk == 35.0


def test_escalation_required_if_error_exists():
    scorer = ValidationScorer()

    issues = [
        ValidationIssue(code="ERR", severity="error", message="msg", field="a", weight=5.0)
    ]

    assert scorer.escalation_required(issues, 5.0) is True


def test_escalation_required_if_high_risk_code_exists():
    scorer = ValidationScorer()

    issues = [
        ValidationIssue(code="HIGH_RISK_EMBARGOS", severity="warning", message="msg", field="a", weight=20.0)
    ]

    assert scorer.escalation_required(issues, 20.0) is True


def test_escalation_required_if_risk_threshold_reached():
    scorer = ValidationScorer()

    issues = []
    assert scorer.escalation_required(issues, 40.0) is True