# Support Desk AI

A small Python project for exploring support ticket triage, evaluating keyword rules, and representing text as word-count vectors.

The current classifier uses explicit keyword rules. It runs locally with the Python standard library and does not require an API key or a trained model.

## Features

- Classify tickets as `billing`, `account_access`, `technical_issue`, or `needs_review`.
- Match keywords and phrases without case sensitivity, using word boundaries to avoid partial-word matches.
- Send tickets with no matching category or multiple matching categories to `needs_review`.
- Load labeled CSV files and validate their structure, IDs, and labels.
- Report a confusion matrix, accuracy, precision, and recall.
- Compare baseline and candidate rules on a separate validation dataset.
- Demonstrate tokenization, vocabulary building, word-count vectors, and dot-product similarity.

## Requirements

- Python 3.10 or newer.
- `pytest` to run the tests. The application scripts have no third-party dependencies.

## Setup

Download or clone this repository, then open a terminal in the project folder:

```bash
cd support-desk-ai
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
```

On Windows, use `py -m venv .venv` to create the environment and `.venv\Scripts\Activate.ps1` to activate it in PowerShell.

## Usage

Run these commands from the project folder with the virtual environment activated.

```bash
# Classify built-in examples
python triage.py

# Compare predictions with the labels in tickets.csv
python ticket_data.py

# Evaluate the current rules on tickets.csv
python evaluate.py

# Compare baseline and candidate rules on validation.csv
python compare_rules.py

# Explore word-count vectors and similarity scores
python text_vectors.py

# Run the test suite
python -m pytest -q
```

You can also import the classifier into your own Python code:

```python
from triage import classify_ticket

print(classify_ticket("I need a refund."))
# billing

print(classify_ticket("I forgot my password."))
# account_access

print(classify_ticket("The app crashes on launch."))
# technical_issue

print(classify_ticket("I can't sign in and I need a refund."))
# needs_review
```

## Classification rules

| Category | Keywords and phrases |
| --- | --- |
| `billing` | `charged`, `invoice`, `refund`, `billed` |
| `account_access` | `sign in`, `login`, `password` |
| `technical_issue` | `crashes`, `freezes`, `error code` |
| `needs_review` | No category matches, or more than one category matches |

Edit `KEYWORDS` in `triage.py` to change the default rules. You can also supply a custom rule dictionary through `classify_ticket(text, keywords=your_rules)`.

## Dataset format

Both CSV files use these columns in this exact order:

```csv
ticket_id,text,expected_label
T001,I was CHARGED twice.,billing
T002,I forgot my password.,account_access
T003,"My password is fine, but the app crashes.",technical_issue
```

Ticket IDs must be nonempty and unique within each file. Text must be nonempty, and labels must be one of the four supported categories. Text containing commas must be quoted.

`tickets.csv` contains six sample tickets. `validation.csv` contains eight tickets for comparing rule changes.

## Project files

| File | Purpose |
| --- | --- |
| `triage.py` | Keyword rules, classifier, and example predictions |
| `ticket_data.py` | Ticket data class, CSV loading, and validation |
| `evaluate.py` | Confusion matrix and classification metrics |
| `compare_rules.py` | Baseline/candidate comparison, review rates, and changed predictions |
| `text_vectors.py` | Word-count vectors and dot-product similarity demo |
| `tickets.csv` | Sample labeled tickets |
| `validation.csv` | Separate rule-comparison dataset |
| `test_triage.py` | Classification tests |
| `test_ticket_data.py` | CSV loading and validation tests |

## Limitations

The classifier matches words and phrases without understanding context or negation. For example, `My password is fine, but the app crashes.` matches two categories and returns `needs_review`, even though its dataset label is `technical_issue`. Evaluation scripts display these disagreements so rule changes can be assessed.

The included datasets are small examples; their metrics do not establish performance on real support traffic. The text vector demo is separate from the classifier and uses raw word counts with unnormalized dot-product scores.
