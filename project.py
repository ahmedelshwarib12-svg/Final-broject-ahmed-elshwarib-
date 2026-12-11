"""Expense Tracker - متتبع المصروفات

برنامج بسيط من سطر الأوامر لتسجيل المصروفات وعرض الإجمالي
وتقسيمها حسب الفئة. البيانات بتتحفظ في ملف expenses.json.
"""

import json
import os
from datetime import date

DATA_FILE = "expenses.json"


def main():
    expenses = load_expenses(DATA_FILE)

    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expense (إضافة مصروف)")
        print("2. Show all expenses (عرض الكل)")
        print("3. Total (الإجمالي)")
        print("4. Totals by category (حسب الفئة)")
        print("5. Quit (خروج)")

        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            try:
                amount = parse_amount(input("Amount: "))
            except ValueError as e:
                print(f"Error: {e}")
                continue
            category = input("Category: ").strip() or "general"
            description = input("Description: ").strip()
            add_expense(expenses, amount, category, description)
            save_expenses(DATA_FILE, expenses)
            print("Expense added.")
        elif choice == "2":
            if not expenses:
                print("No expenses yet.")
            for i, e in enumerate(expenses, start=1):
                print(
                    f"{i}. {e['date']} | {e['category']} | "
                    f"{e['amount']:.2f} | {e['description']}"
                )
        elif choice == "3":
            print(f"Total: {total_expenses(expenses):.2f}")
        elif choice == "4":
            totals = totals_by_category(expenses)
            if not totals:
                print("No expenses yet.")
            for category, total in totals.items():
                print(f"{category}: {total:.2f}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


def parse_amount(value):
    """Convert user input to a positive float, or raise ValueError."""
    try:
        amount = float(str(value).strip())
    except ValueError:
        raise ValueError("Amount must be a number")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero")
    return amount


def add_expense(expenses, amount, category, description, when=None):
    """Add a new expense dict to the list and return it."""
    if amount <= 0:
        raise ValueError("Amount must be greater than zero")
    expense = {
        "amount": float(amount),
        "category": category.strip().lower() or "general",
        "description": description.strip(),
        "date": when or date.today().isoformat(),
    }
    expenses.append(expense)
    return expense


def total_expenses(expenses):
    """Return the sum of all expense amounts."""
    return sum(e["amount"] for e in expenses)


def totals_by_category(expenses):
    """Return a dict mapping each category to its total amount."""
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return totals


def load_expenses(path):
    """Load expenses from a JSON file (empty list if missing/invalid)."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_expenses(path, expenses):
    """Save expenses to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
