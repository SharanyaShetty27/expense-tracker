import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Enter category (e.g., Food, Transport, Bills): ").strip().title()
    if not category:
        category = "Uncategorized"

    description = input("Enter description: ").strip()
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    expenses.append({
        "amount": amount,
        "category": category,
        "description": description,
        "date": date_str
    })
    save_expenses(expenses)
    print("Expense added successfully!")


def list_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    for idx, item in enumerate(expenses, start=1):
        print(f"{idx}. [{item['date']}] {item['category']}: ₹{item['amount']:.2f} - {item['description']}")


def total_by_category(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    totals = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0) + item["amount"]

    print("\n--- Total by Category ---")
    for cat, total in totals.items():
        print(f"{cat}: ₹{total:.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add an expense")
        print("2. List all expenses")
        print("3. Show total by category")
        print("4. Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            total_by_category(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()