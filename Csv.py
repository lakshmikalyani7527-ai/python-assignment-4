import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"

# Load expenses from CSV
def load_expenses():
    expenses = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append({
                    "date": row["date"],
                    "category": row["category"],
                    "amount": float(row["amount"])
                })

    return expenses


# Save expenses to CSV
def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["date", "category", "amount"]
        )
        writer.writeheader()
        writer.writerows(expenses)


# Add a new expense
def add_expense(expenses):
    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
        category = input("Enter category: ").strip()
        amount = float(input("Enter amount: "))

        if not category or amount <= 0:
            print("Enter a valid category and positive amount.")
            return

        expenses.append({
            "date": date,
            "category": category,
            "amount": amount
        })

        save_expenses(expenses)
        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount!")


# Display all expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\nDate         Category       Amount")
    print("-----------------------------------")

    for e in expenses:
        print(f"{e['date']}   {e['category']:<14} ₹{e['amount']:.2f}")


# Category-wise spending
def category_summary(expenses):
    totals = defaultdict(float)

    for e in expenses:
        totals[e["category"]] += e["amount"]

    print("\nCategory-wise Spending:")

    for category, total in totals.items():
        print(f"{category}: ₹{total:.2f}")


# Monthly summary
def monthly_summary(expenses):
    month = input("Enter month (YYYY-MM): ")

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format!")
        return

    monthly = [
        e for e in expenses if e["date"].startswith(month)
    ]

    if not monthly:
        print("No expenses found for this month.")
        return

    total = sum(e["amount"] for e in monthly)

    category_totals = defaultdict(float)
    for e in monthly:
        category_totals[e["category"]] += e["amount"]

    highest = max(category_totals, key=category_totals.get)

    days = datetime.strptime(month, "%Y-%m").replace(
        day=28
    ).day

    import calendar
    days = calendar.monthrange(
        int(month[:4]), int(month[5:])
    )[1]

    average = total / days

    print("\nMONTHLY SUMMARY")
    print("----------------------")
    print(f"Total spent: ₹{total:.2f}")
    print(f"Highest category: {highest}")
    print(f"Average per day: ₹{average:.2f}")


# Main program
expenses = load_expenses()

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Category-wise Summary")
    print("4. Monthly Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        view_expenses(expenses)
    elif choice == "3":
        category_summary(expenses)
    elif choice == "4":
        monthly_summary(expenses)
    elif choice == "5":
        save_expenses(expenses)
        print("Expenses saved. Thank you!")
        break
    else:
        print("Invalid choice. Try again.")