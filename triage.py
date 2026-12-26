import re

KEYWORDS = {
    "billing": ("charged", "invoice", "refund","billed"),
    "account_access": ("sign in", "login", "password"),
    "technical_issue": ("crashes", "freezes", "error code"),
}

def classify_ticket(
    text: str,
    *,
    keywords: dict[str, tuple[str, ...]] | None = None,
    ) -> str:
    
    rules = KEYWORDS if keywords is None else keywords
    
    normalized = text.casefold()
    matching_categories = []
    
    for category, phrases in rules.items():
        if any(re.search(rf"\b{re.escape(phrase)}\b",normalized) is not None for phrase in phrases):
            matching_categories.append(category)
        
    if len(matching_categories)==1:
            return matching_categories[0]
    else:
        return "needs_review"


if __name__ == "__main__":
    examples = [
        "I was CHARGED twice.",
        "My password is fine, but the app crashes.",
        "How do I change my display name?",
        "My card was billed twice.",
        "I need a refund for a duplicate invoice.",
        "Can you remove my passwordless sign-in option?"
    ]
    
    for example in examples:
        print(f"{classify_ticket(example)}| {example}")
    
    