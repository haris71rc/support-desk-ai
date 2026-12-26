import csv
from dataclasses import dataclass
from pathlib import Path

from triage import KEYWORDS , classify_ticket

ALLOWED_LABELS = {*KEYWORDS, "needs_review"}

@dataclass(frozen=True)
class Ticket: 
    ticket_id: str
    text: str
    expected_label: str
    
def load_tickets(path: Path) -> list[Ticket]:
    tickets: list[Ticket] = []
    seen_ids: set[str] = set()
    
    with path.open(encoding="utf-8",newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        
        if reader.fieldnames != ["ticket_id", "text", "expected_label"]:
            raise ValueError(
                "Expected CSV columns in this order: "
                "ticket_id,text,expected_label"
            )
        
        for row in reader:
            location = f"{path.name} , line {reader.line_num}"
            
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"{location}: wrong number of columns")
            
            ticket_id = row["ticket_id"].strip()
            text = row["text"]
            expected_label = row["expected_label"].strip()
            
            if not ticket_id:
                raise ValueError(f"{location}: ticket ID is blank")
            
            if not text:
                raise ValueError(f"{location}: ticket text is blank")
            
            if expected_label not in ALLOWED_LABELS:
                raise ValueError(
                    f"{location}: unknown label {expected_label!r}"
                )
            
            if ticket_id in seen_ids:
                raise ValueError(f"{location}: duplicate ticket ID {ticket_id}")
            
            seen_ids.add(ticket_id)
            tickets.append(Ticket(ticket_id,text,expected_label))
            
    return tickets


if __name__ == "__main__":
    csv_path = Path(__file__).with_name("tickets.csv")
    
    for ticket in load_tickets(csv_path):
        prediction = classify_ticket(ticket.text)
        status = "MATCH" if prediction == ticket.expected_label else "MISMATCH"
        
        print(
            f"{ticket.ticket_id} | expected={ticket.expected_label} "
            f"| predicted={prediction} | {status}"
        )
