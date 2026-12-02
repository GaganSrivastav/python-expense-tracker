def show_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. Show total spending")
    print("4. Exit")


def add_expense(expenses):
    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            print("Expense must be greater than zero.")
            return

        description = input("Enter expense description: ").strip()
        if not description:
            description = "General expense"

        expenses.append({"description": description, "amount": amount})
        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid numeric amount.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\nYour Expenses:")
    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['description']} "
            f"- Rs. {expense['amount']:.2f}"
        )


def show_total(expenses):
    total = 0.0

    for expense in expenses:
        total = total + expense["amount"]

    print(f"Total spent: Rs. {total:.2f}")


def main():
    expenses = []

    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            print("Thank you for using the Expense Tracker!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
