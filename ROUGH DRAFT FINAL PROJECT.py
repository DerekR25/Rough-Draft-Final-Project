expenses = []

print("Welcome to the Expense Tracker")

while True:
    print("\n*** Expense Tracker Menu ***")
    print("1) Add a new expense")
    print("2) View all current expenses")
    print("3) View total of all expenses")
    print("4) Search expenses by category")
    print("5) Remove an expense")
    print("6) Quit program")

    choice = input("Choose an option (1-6): ")

    if choice == "1":
        date = input("Enter the date: ")
        category = input("Enter the category: ")
        description = input("Enter a short description: ")
        amount = float(input("Enter the amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        print("Expense added.")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
            print("\nCurrent Expenses:")
            for i, e in enumerate(expenses):
                print(f"{i+1}. {e['date']} - {e['category']} - {e['description']} - ${e['amount']}")

    elif choice == "3":
        total = 0
        for e in expenses:
            total += e["amount"]
        print("Total spent:", total)

    elif choice == "4":
        search_category = input("Enter category to search: ")
        found = False

        for e in expenses:
            if e["category"].lower() == search_category.lower():
                print(f"{e['date']} - {e['description']} - ${e['amount']}")
                found = True

        if not found:
            print("No expenses found in this category.")

    elif choice == "5":
        if len(expenses) == 0:
            print("No expenses to remove.")
        else:
            print("Expenses:")
            for i, e in enumerate(expenses):
                print(f"{i+1}. {e['date']} - {e['category']} - {e['description']} - ${e['amount']}")

            index = int(input("Which expense to remove? (number): "))
            if 1 <= index <= len(expenses):
                expenses.pop(index - 1)
                print("Expense removed.")
            else:
                print("Invalid number.")

    elif choice == "6":
        print("Goodbye")
        break

    else:
        print("Invalid choice, try again.")
