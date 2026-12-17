
import csv
import os
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]

CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Load all expenses
def load_expenses():
    create_file()

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


# Save a new expense
def save_expense(row):
    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# Validate date
def validate_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# Validate amount
def validate_amount(amount):
    try:
        value = float(amount)
        return value > 0
    except ValueError:
        return False


# Add expense
def add_expense():
    print("\n===== ADD EXPENSE =====")

    date = input("Enter date (YYYY-MM-DD): ")

    if not validate_date(date):
        print("Invalid date! Please use YYYY-MM-DD format.")
        return

    print("\nAvailable Categories:")
    for category in CATEGORIES:
        print("-", category)

    category = input("Enter category: ").strip().title()

    if category not in CATEGORIES:
        print("Invalid category! Please select from the given categories.")
        return

    description = input("Enter description: ").strip()

    if not description:
        print("Description cannot be empty!")
        return

    amount = input("Enter amount: ")

    if not validate_amount(amount):
        print("Invalid amount! Please enter a positive number.")
        return

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": str(float(amount))
    }

    save_expense(expense)

    print("\nExpense added successfully!")


# View all expenses
def view_expenses():
    print("\n===== ALL EXPENSES =====")

    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    print("-" * 75)
    print(f"{'Date':<15}{'Category':<12}{'Description':<25}{'Amount':>10}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['date']:<15}"
            f"{expense['category']:<12}"
            f"{expense['description']:<25}"
            f"{float(expense['amount']):>10.2f}"
        )

    print("-" * 75)


# Filter expenses
def filter_expenses():
    print("\n===== FILTER EXPENSES =====")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ")

    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    filtered = []

    if choice == "1":
        category = input("Enter category: ").strip().title()

        filtered = [
            e for e in expenses
            if e["category"].lower() == category.lower()
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ")

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format! Use YYYY-MM.")
            return

        filtered = [
            e for e in expenses
            if e["date"][:7] == month
        ]

    else:
        print("Invalid choice!")
        return

    if not filtered:
        print("No matching expenses found!")
        return

    print("\n===== FILTERED EXPENSES =====")

    for expense in filtered:
        print(
            expense["date"], "|",
            expense["category"], "|",
            expense["description"], "|",
            expense["amount"]
        )


# Category summary
def summary():
    print("\n===== EXPENSE SUMMARY =====")

    expenses = load_expenses()

    if not expenses:
        print("No expenses available!")
        return

    totals = defaultdict(float)
    grand_total = 0
    biggest_expense = None

    for expense in expenses:
        amount = float(expense["amount"])

        totals[expense["category"]] += amount
        grand_total += amount

        if biggest_expense is None or amount > float(biggest_expense["amount"]):
            biggest_expense = expense

    print("\nCategory-wise Spending:")

    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")

    print(f"\nGrand Total: Rs. {grand_total:.2f}")

    print("\nBiggest Single Expense:")
    print("Description:", biggest_expense["description"])
    print("Category:", biggest_expense["category"])
    print("Amount: Rs.", biggest_expense["amount"])


# Main menu
def main():

    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            summary()

        elif choice == "5":
            print("\nThank you for using Personal Expense Tracker!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


if __name__ == "__main__":
    main()
