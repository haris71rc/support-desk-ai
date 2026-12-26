import pytest

from ticket_data import Ticket, load_tickets


HEADER = "ticket_id,text,expected_label\n"


def test_load_tickets_preserves_comma_in_quoted_text(tmp_path):
    path = tmp_path / "tickets.csv"
    path.write_text(
        HEADER + 'T005,"My password is fine, but the app crashes.",technical_issue\n',
        encoding="utf-8",
    )

    tickets = load_tickets(path)

    assert tickets == [
        Ticket(
            ticket_id="T005",
            text="My password is fine, but the app crashes.",
            expected_label="technical_issue",
        )
    ]


@pytest.mark.parametrize(
    ("row", "message"),
    [
        ("T008,The app freezes.\n", "wrong number of columns"),
        ("T008,The app freezes.,\n", "unknown label ''"),
        ("T008,The app freezes.,payments\n", "unknown label 'payments'"),
    ],
    ids=["missing-label", "empty-label", "invalid-label"],
)
def test_load_tickets_rejects_invalid_rows(tmp_path, row, message):
    path = tmp_path / "tickets.csv"
    path.write_text(HEADER + row, encoding="utf-8")

    with pytest.raises(ValueError, match=message):
        load_tickets(path)