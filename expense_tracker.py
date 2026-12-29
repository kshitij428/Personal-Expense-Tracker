
print("===== PERSONAL EXPENSE TRACKER =====")

budget = float(input("Enter your monthly budget: "))

expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter expense name: ")
        amount = float(input("Enter amount: "))

        expenses.append((item, amount))
        print("Expense added successfully!")

    elif choice == "2":
        print("\nYour Expenses:")

        for item, amount in expenses:
            print(item, ":", amount)

    elif choice == "3":
        total = sum(amount for item, amount in expenses)
        print("Total Expense:", total)

    elif choice == "4":
        total = sum(amount for item, amount in expenses)
        balance = budget - total

        print("Remaining Budget:", balance)

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")
