from collections import Counter
from pathlib import Path
from ticket_data import load_tickets
from triage import KEYWORDS,classify_ticket

def format_rate(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return "Undefined denominator (denominator==0)"
    
    return f"{numerator / denominator: .1%} ({numerator}/{denominator})"


def main()-> None:
    labels = [*KEYWORDS , "needs_review"]
    path = Path(__file__).with_name("tickets.csv")
    tickets = load_tickets(path=path)
    counts: Counter[tuple[str,str]] = Counter()
    
    for ticket in tickets:
        actual = ticket.expected_label
        predicted = classify_ticket(ticket.text)
        counts[(actual,predicted)]+=1
        
        if actual != predicted:
            print(f"{ticket.ticket_id} expected {actual}, predicted {predicted}")
            
    print("\nConfusion matix (rows = actual and column = predicted)")
    print("\t".join(["actual/predicted", *labels]))
    
    
    for actual in labels:
        row = [str(counts[(actual,predicted)]) for predicted in labels]
        print("\t".join([actual, *row]))
    
    correct = sum(counts[(label,label)] for label in labels)
    print(f"\nAccuracy is {format_rate(correct, len(tickets))}")
    
    print("\nPer-category metrics")
    
    for label in labels:
        true_positive = counts[(label,label)]
        predicted_count = sum(counts[(actual,label)] for actual in labels)
        actual_count = sum(counts[(label,actual)] for actual in labels)
        
        precision = format_rate(true_positive,predicted_count)
        recall = format_rate(true_positive,actual_count)
        
        print(f"{label} | precision {precision} and recall {recall}")
    
    

if __name__ == "__main__":
    main()