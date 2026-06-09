import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

# Create CSV file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Description", "Amount", "Category", "Date"])


def add_expense():
    desc = input("Enter expense description: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/Shopping): ")

    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([desc, amount, category, date])

    print("Expense added successfully!")


def view_expenses():
    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        next(reader)

        print("\nAll Expenses:")
        for row in reader:
            print(
                f"Description: {row[0]}, Amount: ₹{row[1]}, Category: {row[2]}, Date: {row[3]}"
            )


def search_category():
    category = input("Enter category to search: ")

    found = False

    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        next(reader)

        print(f"\nExpenses in {category}:")

        for row in reader:
            if len(row) >= 4:
                if row[2].lower() == category.lower():
                    print(
                        f"Description: {row[0]}, Amount: ₹{row[1]}, Date: {row[3]}"
                    )
                    found = True

    if not found:
        print("No expenses found in this category.")


def category_total():
    category = input("Enter category: ")
    total = 0

    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            if len(row) >= 4:
                if row[2].lower() == category.lower():
                    total += float(row[1])

    print(f"Total spent on {category}: ₹{total}")


def monthly_total():
    month = input("Enter month (YYYY-MM): ")
    total = 0

    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            if len(row) >= 4:
                if row[3].startswith(month):
                    total += float(row[1])

    print(f"Monthly Total: ₹{total}")


while True:
    print("\n===== Expense Tracker 2.0 =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search by Category")
    print("4. Category Total")
    print("5. Monthly Total")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        search_category()

    elif choice == "4":
        category_total()

    elif choice == "5":
        monthly_total()

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")