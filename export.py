
import csv
import db

def export_expenses():
    expenses = db.search()

    if not expenses:
        print("No expenses found to export.")
        return

    with open("expenses.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["ID", "Amount", "Category", "Date", "Note"])

        writer.writerows(expenses)

    print("Expenses exported successfully!")
    print("File created: expenses.csv")
