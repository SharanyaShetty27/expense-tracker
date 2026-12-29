# CLI Expense Tracker

A lightweight command-line expense tracker built in Python that saves your spending records locally in a JSON file.

## Features
- **Add an Expense:** Log an amount, category, and short description with an automatic timestamp.
- **List All Expenses:** View a numbered history of all recorded transactions.
- **Total by Category:** Group and sum expenses by category to see where your money goes.
- **Persistent Storage:** Automatically reads from and writes to `expenses.json`.

## Prerequisites
- Python 3.6 or higher (uses only standard library modules: `json`, `os`, `datetime`).

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd expense-tracker
   ```
2. Run the program:
   ```bash
   python tracker.py
   ```
