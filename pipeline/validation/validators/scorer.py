from pipeline.validation.models import ValidationIssue


def score_issues(issues: list[ValidationIssue]) -> float:
    score = 100.0

    for issue in issues:
        if issue.severity == "error":
            score -= 15
        elif issue.severity == "warning":
            score -= 5

    return max(score, 0.0)