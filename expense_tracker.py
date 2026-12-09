"""RupeeTrack: a small command-line expense tracker for learning Python."""

import json
import math
from pathlib import Path


DATA_FILE = Path(__file__).with_name("expenses.json")


def parse_amount(text):
    """Convert text to a positive number, or explain why it is invalid."""
    try:
        amount = float(text)
    except ValueError:
        raise ValueError("Enter a number, such as 125.50.") from None

    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("The amount must be greater than zero.")
    return amount


def create_expense(amount_text, category, note=""):
    """Build one expense dictionary after checking the user's values."""
    amount = parse_amount(amount_text)
    category = category.strip()
    if not category:
        raise ValueError("A category cannot be empty.")

    return {
        "amount": amount,
        "category": category,
        "note": note.strip(),
    }


def load_expenses(file_path=None):
    """Read the saved list, using an empty list the first time the app runs."""
    if file_path is None:
        file_path = DATA_FILE

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        return []

    if not isinstance(expenses, list):
        raise ValueError("The saved data must contain a list of expenses.")
    return expenses


def save_expenses(expenses, file_path=None):
    """Write the list of expense dictionaries to a readable JSON file."""
    if file_path is None:
        file_path = DATA_FILE

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2)


def ask_for_amount():
    """Keep asking until the user enters a valid positive amount."""
    while True:
        amount_text = input("Amount in rupees: ")
        try:
            return parse_amount(amount_text)
        except ValueError as error:
            print(error)


def ask_for_category():
    """Keep asking until the user enters a non-empty category."""
    while True:
        category = input("Category (for example, food): ").strip()
        if category:
            return category
        print("A category cannot be empty.")


def add_expense(expenses):
    """Ask for an expense, add it to the list, and save the updated list."""
    amount = ask_for_amount()
    category = ask_for_category()
    note = input("Note (optional): ").strip()
    expense = create_expense(str(amount), category, note)
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Saved ₹{amount:,.2f} for {category}.")


def show_expenses(expenses):
    """Print each expense, or a helpful message when the list is empty."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\nExpense history")
    print("-" * 52)
    for number, expense in enumerate(expenses, start=1):
        line = (
            f"{number:>2}. ₹{expense['amount']:,.2f} | "
            f"{expense['category']}"
        )
        if expense["note"]:
            line += f" | {expense['note']}"
        print(line)


def show_total(expenses):
    """Add the amounts together and print the total."""
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total across {len(expenses)} expense(s): ₹{total:,.2f}")


def main():
    """Load saved expenses and run the menu until the user chooses to quit."""
    try:
        expenses = load_expenses()
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Could not load expenses: {error}")
        return

    while True:
        print("\n" + "=" * 38)
        print("RupeeTrack | Personal Expense Tracker")
        print("=" * 38)
        print("  1  Add an expense")
        print("  2  View expenses")
        print("  3  Show total")
        print("  4  Quit")
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            try:
                add_expense(expenses)
            except OSError as error:
                print(f"Could not save expenses: {error}")
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
