import csv
import os

FILE_NAME = "expenses.csv"


# Create CSV file
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Description", "Category", "Amount", "Month"])


# Add Expense
def add_expense():
    description = input("Enter Description: ")
    category = input("Enter Category (Food/Travel/Shopping/etc): ")

    while True:
        try:
            amount = float(input("Enter Amount: "))
            break
        except ValueError:
            print("Please enter a valid amount.")

    month = input("Enter Month (Example: July): ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([description, category, amount, month])

    print("\nExpense Added Successfully!\n")


# View Expenses
def view_expenses():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        print("\n---------------- Expense List ----------------")
        print("{:<20}{:<15}{:<12}{:<10}".format(
            "Description", "Category", "Amount", "Month"))
        print("-"*60)

        for row in reader:
            print("{:<20}{:<15}{:<12}{:<10}".format(
                row[0], row[1], row[2], row[3]))
        print()


# Search by Category
def search_category():
    search = input("Enter Category: ").lower()

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        print("\nMatching Expenses\n")

        for row in reader:
            if row[1].lower() == search:
                print(
                    f"Description: {row[0]} | Amount: ₹{row[2]} | Month: {row[3]}")
                found = True

    if not found:
        print("No Expense Found!")


# Total Per Category
def total_category():
    totals = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            category = row[1]
            amount = float(row[2])

            if category in totals:
                totals[category] += amount
            else:
                totals[category] = amount

    print("\nTotal Expense Per Category\n")

    for category, total in totals.items():
        print(f"{category} : ₹{total:.2f}")

    print()


# Monthly Spending
def monthly_spending():
    totals = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            month = row[3]
            amount = float(row[2])

            if month in totals:
                totals[month] += amount
            else:
                totals[month] = amount

    print("\nMonthly Spending\n")

    for month, total in totals.items():
        print(f"{month} : ₹{total:.2f}")

    print()


# Menu
def menu():

    create_file()

    while True:

        print("========== Expense Tracker 2.0 ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search By Category")
        print("4. Total Per Category")
        print("5. Monthly Spending")
        print("6. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_category()

        elif choice == "4":
            total_category()

        elif choice == "5":
            monthly_spending()

        elif choice == "6":
            print("\nThank You!")
            break

        else:
            print("Invalid Choice!\n")


if __name__ == "__main__":
    menu()