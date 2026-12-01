import os 
import json

FILENAME = "C:\\Users\\Hp\\Desktop\\Python fundamentals\\expense-tracker\\expenses.json"
# ==========================================
# 1. FILE HANDLING LAYER (Disk <-> Memory)
# ==========================================
def load_expenses(filename = FILENAME):
    if not os.path.exists(filename):
        print(f"File '{filename}' does not exist. Returning an empty list.")
        return []

    try :
        with open(filename, "r",encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError) as e:
        return []


def save_expenses(expenses, filename=FILENAME):
    """Serializes the in-memory list of dicts and writes it to disk."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)
        print(f"Expenses saved to '{filename}'.")

# ==========================================
# 2. CORE LOGIC LAYER (Dict & List Operations)
# ==========================================
def add_expense(expenses, item, category, amount, date):
    """Creates a new expense dict with a unique ID and appends it to the list."""
    next_id = 1 if not expenses else max(exp["id"] for exp in expenses) + 1

    expense = {
        "id": next_id,
        "item": item,
        "category": category.strip().lower(),
        "amount": amount,
        "date": date,
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Added '{item}' (ID: {next_id}) successfully.")

def view_expenses(expenses):
    """Displays all recorded expenses formatted cleanly."""
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    for exp in expenses:
        print(
            f"[{exp['id']}] {exp['date']} | {exp['category'].capitalize()} "
            f"| {exp['item']} : ₹{exp['amount']:.2f}"
        )

def delete_expense(expenses, expense_id):
    """Finds an expense dict by its 'id' key, removes it, and syncs to disk."""
    for exp in expenses:
        if exp["id"] == expense_id:
            expenses.remove(exp)
            save_expenses(expenses)
            print(f"Deleted expense ID {expense_id} ('{exp['item']}').")
            return True

    print(f"No expense found with ID {expense_id}.")
    return False

def get_category_totals(expenses):
    """Aggregates amounts into a fresh dictionary keyed by category."""
    totals = {}
    for exp in expenses:
        category = exp["category"]
        totals[category] = totals.get(category, 0.0) + exp["amount"]
    return totals
# ==========================================
# 3. CLI INTERFACE LAYER
# ==========================================
def main():
    expenses = load_expenses()
    print("Welcome to the Expense Tracker!")

    while True:
        print("\nChoose an option:")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Delete Expense by ID")
        print("4. Category Summary")
        print("q. Quit")

        choice = input("Enter your choice: ").strip().lower()

        if choice == "1":
            item = input("Enter expense item: ").strip()
            category = input("Enter category: ").strip()
            try:
                amount = float(input("Enter amount: "))
            except ValueError:
                print("Invalid amount. Please enter a numeric value.")
                continue
            date = input("Enter date (DD-MM-YYYY): ").strip()
            add_expense(expenses, item, category, amount, date)
            print("Expense added successfully.")

        elif choice == "2":
            view_expenses(expenses)
            print("Expenses displayed successfully.")

        elif choice == "3":
            view_expenses(expenses)
            if expenses:
                try:
                    target_id = int(input("Enter the ID of the expense to delete: "))
                    delete_expense(expenses, target_id)
                except ValueError:
                    print("Invalid ID. Please enter a whole number.")
                    continue
            else:
                print("No expenses to delete.") 

        elif choice == "4":
            totals = get_category_totals(expenses)
            if not totals:
                print("\nNo expenses to summarize.")
            else:
                print("\n--- Category Totals ---")
                for category, total in totals.items():
                    print(f"{category.capitalize()}: ₹{total:.2f}")

        elif choice == "q":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
