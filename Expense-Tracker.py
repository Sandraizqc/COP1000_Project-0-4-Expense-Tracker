# Initialize data structures
expenses = []
categories = {
    "food": 0,
    "transport": 0,
    "entertainment": 0,
    "other": 0
}
payees = []  # Added for menu option 3

# Function to add an expense
def add_expense():
    try:
        amount = float(input("Enter expense amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    category = input("Choose category (food, transport, entertainment, other): ").strip().lower()
    if category not in categories:
        print("Invalid category. Saving under 'other'.")
        category = "other"

    payee = input("Enter payee name: ").strip().title()

    # Store expense as a dictionary
    expenses.append({"amount": amount, "category": category, "payee": payee})
    categories[category] += amount

    # Add payee if not already in the list
    if payee not in payees:
        payees.append(payee)

    print(f"Added ${amount:.2f} to {category} category for {payee}.\n")

# Function to view all expenses
def view_expenses():
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    print("\n--- Expense List ---")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. Amount: ${expense['amount']:.2f}, Category: {expense['category']}, Payee: {expense['payee']}")

    print("\n--- Totals by Category ---")
    for category, total in categories.items():
        print(f"{category.capitalize()}: ${total:.2f}")
    print()

# Function to view all payees
def view_payees():
    if not payees:
        print("No payees recorded yet.\n")
        return

    print("\n--- Payees List ---")
    for i, name in enumerate(payees, start=1):
        print(f"{i}. {name}")
    print()

# Function to calculate total expenses
def calculate_total():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total expenses: ${total:.2f}\n")

# ----------- MAIN PROGRAM LOOP -----------
while True:
    print("=== Expense Tracker Menu ===")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Payees")
    print("4. View Total")
    print("5. Exit")

    choice = input("Choose option (1-5): ").strip()

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        view_payees()
    elif choice == "4":
        calculate_total()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Try again.\n")
