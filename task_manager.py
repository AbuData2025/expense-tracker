# -*- coding: utf-8 -*-

import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"

# Load existing expenses or create a new file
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
def add_expense(amount, category, description=""):
    expenses = load_expenses()
    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    expenses.append(expense)
    save_expenses(expenses)
    print("✅ Expense added!")

# View all expenses
def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['amount']} - {exp['category']} ({exp['date']}) {exp['description']}")

# Summary
def summary():
    expenses = load_expenses()
    if not expenses:
        print("No expenses to summarize.")
        return
    total = sum(exp["amount"] for exp in expenses)
    print(f"💰 Total spent: {total}")
    categories = {}
    for exp in expenses:
        categories[exp["category"]] = categories.get(exp["category"], 0) + exp["amount"]
    print("📊 Spending by category:")
    for cat, amt in categories.items():
        print(f"  {cat}: {amt}")

# Menu
def menu():
    while True:
        print("\n📌 Expense Tracker Menu")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Summary")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            try:
                amount = float(input("Enter amount: "))
                category = input("Enter category: ")
                description = input("Enter description (optional): ")
                add_expense(amount, category, description)
            except ValueError:
                print("⚠️ Please enter a valid number for amount.")
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            summary()
        elif choice == "4":
            print("👋 Goodbye My lover, Goodbye My Friend!")
            break
        else:
            print("⚠️ Invalid choice. Try again.")

if __name__ == "__main__":
    menu()

