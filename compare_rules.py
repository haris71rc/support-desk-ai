from collections import Counter
from pathlib import Path

from ticket_data import Ticket, load_tickets
from triage import classify_ticket


BASELINE_RULES = {
    "billing": ("charged", "invoice", "refund"),
    "account_access": ("sign in", "login", "password"),
    "technical_issue": ("crashes", "freezes", "error code"),
}

CANDIDATE_RULES = {
    **BASELINE_RULES,
    "billing": BASELINE_RULES["billing"] + ("billed",),
}


def format_rate(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return "undefined"

    return f"{numerator / denominator:.1%} ({numerator}/{denominator})"


def print_metrics(tickets: list[Ticket], predictions: list[str]) -> None:
    counts = Counter(
        (ticket.expected_label, predicted)
        for ticket, predicted in zip(tickets, predictions)
    )
    labels = [*BASELINE_RULES, "needs_review"]

    correct = sum(counts[(label, label)] for label in labels)
    print(f"Accuracy: {format_rate(correct, len(tickets))}")

    for label in labels:
        true_positives = counts[(label, label)]
        predicted_count = sum(counts[(actual, label)] for actual in labels)
        actual_count = sum(counts[(label, predicted)] for predicted in labels)

        precision = format_rate(true_positives, predicted_count)
        recall = format_rate(true_positives, actual_count)
        print(f"{label} | precision={precision} | recall={recall}")

    reviews = predictions.count("needs_review")
    print(f"Review rate: {format_rate(reviews, len(tickets))}")


def main() -> None:
    path = Path(__file__).with_name("validation.csv")
    tickets = load_tickets(path)

    baseline = [
        classify_ticket(ticket.text, keywords=BASELINE_RULES)
        for ticket in tickets
    ]
    candidate = [
        classify_ticket(ticket.text, keywords=CANDIDATE_RULES)
        for ticket in tickets
    ]

    for name, predictions in [
        ("BASELINE", baseline),
        ("CANDIDATE", candidate),
    ]:
        print(f"\n{name}")
        print_metrics(tickets, predictions)

    print("\nCHANGED PREDICTIONS")
    for ticket, before, after in zip(tickets, baseline, candidate):
        if before != after:
            print(
                f"{ticket.ticket_id} | expected={ticket.expected_label} "
                f"| before={before} | after={after}"
            )


if __name__ == "__main__":
    main()