import json
import csv
import os
from tabulate import tabulate

# File where we store all expenses
DATA_FILE = "expenses.json"

# Load expenses from file (or create empty list if file doesn't exist)
def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

# Save expenses back to file
def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

# Add a new expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Food, Travel, Shopping, etc.): ")
    amount = float(input("Enter amount: "))
    note = input("Enter note (optional): ")

    expenses = load_expenses()
    expense_id = len(expenses) + 1
    expenses.append({
        "id": expense_id,
        "date": date,
        "category": category,
        "amount": amount,
        "note": note
    })
    save_expenses(expenses)
    print("Expense added successfully!\n")

# View all expenses
def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found.\n")
        return

    table = [[e["id"], e["date"], e["category"], e["amount"], e["note"]] for e in expenses]
    print(tabulate(table, headers=["ID", "Date", "Category", "Amount", "Note"], tablefmt="grid"))
    print()

# View spending summary
def view_summary():
    expenses = load_expenses()
    if not expenses:
        print(" No expenses to summarize.\n")
        return

    total = sum(e["amount"] for e in expenses)
    print(f" Total spending: {total:.2f}")

    category_totals = {}
    for e in expenses:
        category_totals[e["category"]] = category_totals.get(e["category"], 0) + e["amount"]

    print("\n Spending by category:")
    table = [[c, a] for c, a in category_totals.items()]
    print(tabulate(table, headers=["Category", "Total"], tablefmt="grid"))
    print()

# Delete an expense by ID
def delete_expense():
    expenses = load_expenses()
    if not expenses:
        print(" No expenses to delete.\n")
        return

    view_expenses()
    expense_id = int(input("Enter ID of expense to delete: "))
    updated_expenses = [e for e in expenses if e["id"] != expense_id]

    if len(updated_expenses) == len(expenses):
        print("Expense not found.\n")
        return

    # Reassign IDs so they stay in order
    for idx, e in enumerate(updated_expenses, start=1):
        e["id"] = idx

    save_expenses(updated_expenses)
    print("Expense deleted successfully!\n")

# Export all expenses to CSV
def export_to_csv():
    expenses = load_expenses()
    if not expenses:
        print(" No expenses to export.\n")
        return

    with open("expenses.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "date", "category", "amount", "note"])
        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses exported to expenses.csv\n")

# Main program loop
def main():
    while True:
        print(" Expense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Summary")
        print("4. Delete Expense")
        print("5. Export to CSV")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_summary()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            export_to_csv()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
