import re
import csv
import os
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]

def repair_csv():
    repair_csv()

    with open(FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    repaired_rows = []

    for line in lines[1:]:
        positions = [
            match.start()
            for match in re.finditer(r"\d{4}-\d{2}-\d{2}", line)
        ]

        for i, start in enumerate(positions):
            end = positions[i + 1] if i + 1 < len(positions) else len(line)
            record = line[start:end].strip()

            if not record:
                continue

            row = next(csv.reader([record]))

            if len(row) == 4:
                try:
                    datetime.strptime(row[0], "%Y-%m-%d")
                    float(row[3])
                    repaired_rows.append(dict(zip(FIELDS, row)))
                except ValueError:
                    continue

    with open(FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(repaired_rows)


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Load expenses
def load_expenses():
    create_file()
    with open(FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# Save an expense
def save_expense(row):
    create_file()
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# Add a new expense
def add_expense():
    try:
        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")

        category = input("Enter category: ").strip()
        description = input("Enter description: ").strip()

        if not category or not description:
            print("Category and description cannot be empty.")
            return

        amount = float(input("Enter amount: "))

        if amount < 0:
            print("Amount cannot be negative.")
            return

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": f"{amount:.2f}"
        }

        save_expense(expense)
        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount. Please try again.")


# View all expenses
def view_expenses(rows=None):
    if rows is None:
        rows = load_expenses()

    if not rows:
        print("No expenses found.")
        return

    print("\nDate        Category    Description       Amount")
    print("-" * 60)

    for row in rows:
        print(
            f"{row['date']:<12}"
            f"{row['category']:<12}"
            f"{row['description']:<20}"
            f"{row['amount']}"
        )


# Filter expenses
def filter_expenses():
    rows = load_expenses()

    print("1. Filter by category")
    print("2. Filter by month")

    choice = input("Choose filter: ")

    if choice == "1":
        category = input("Enter category: ").strip().lower()
        filtered = [
            row for row in rows
            if row["category"].lower() == category
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format.")
            return

        filtered = [
            row for row in rows
            if row["date"].startswith(month)
        ]

    else:
        print("Invalid choice.")
        return

    view_expenses(filtered)


# Show expense summary

def show_summary():
    rows = load_expenses()

    if not rows:
        print("No expenses available.")
        return

    totals = defaultdict(float)
    valid_rows = []

    for row in rows:
        try:
            amount = float(row["amount"])
            totals[row["category"]] += amount
            valid_rows.append((row, amount))
        except (ValueError, KeyError):
            print("Warning: Found an invalid expense record. Skipping it.")

    if not valid_rows:
        print("No valid expense records found.")
        return

    print("\nCategory-wise Summary")
    print("-" * 30)

    for category, total in totals.items():
        print(f"{category}: {total:.2f}")

    grand_total = sum(amount for row, amount in valid_rows)
    biggest = max(valid_rows, key=lambda item: item[1])

    print(f"\nGrand Total: {grand_total:.2f}")
    print(
        f"Biggest Expense: {biggest[0]['description']} "
        f"({biggest[1]:.2f})"
    )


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
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()


def save_expense(row):
    create_file()
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)
