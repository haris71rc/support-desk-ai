import pytest
from triage import classify_ticket

@pytest.mark.parametrize(
    ("text","expected"),
    [
        ("I need a refund.", "billing"),
        ("I FORGOT MY PASSWORD.", "account_access"),
        ("I can't sign in and I need a refund.", "needs_review"),
        ("How do I change my display name?", "needs_review"),
        (
            "The app crashes when I open passwordless settings.",
            "technical_issue",
        ),
    ],
    ids=["billing", "mixed-case", "multiple-categories", "no-match", "partial-word"],
)

def test_classify_ticket(text, expected):
    prediction = classify_ticket(text=text)
    assert prediction == expected