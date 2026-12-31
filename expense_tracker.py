import csv
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


# Create CSV file
def create_file():
    try:
        open(FILE).close()
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Save expense
def save_expense(row):
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# Load expenses
def load_expenses():
    with open(FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# Add expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date!")
        return

    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))
        if amount < 0:
            print("Amount cannot be negative!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    row = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    save_expense(row)
    print("Expense added successfully!")


# View expenses
def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    for expense in expenses:
        print(expense)


# Filter expenses
def filter_expenses():
    expenses = load_expenses()

    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter choice: ")

    if choice == "1":
        category = input("Enter category: ")
        filtered = [e for e in expenses
                    if e["category"].lower() == category.lower()]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ")
        filtered = [e for e in expenses
                    if e["date"].startswith(month)]

    else:
        print("Invalid choice!")
        return

    for expense in filtered:
        print(expense)

    if not filtered:
        print("No expenses found!")


# Expense summary
def show_summary():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    totals = defaultdict(float)
    grand_total = 0
    biggest_expense = 0

    for expense in expenses:
        amount = float(expense["amount"])
        totals[expense["category"]] += amount
        grand_total += amount

        if amount > biggest_expense:
            biggest_expense = amount

    print("\n--- EXPENSE SUMMARY ---")

    for category, total in totals.items():
        print(category, ":", total)

    print("Grand Total:", grand_total)
    print("Biggest Expense:", biggest_expense)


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

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


main()
    

    