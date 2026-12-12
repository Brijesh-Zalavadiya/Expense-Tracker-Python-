import transcation

print("==========================")
print("     Expense Tracker      ")
print("==========================\n")

username = str(input("Enter your name : "))

print(f"\nWelcome, {username}")

while True:
    print("\n==========================")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transaction")
    print("4. view Balance")
    print("0. exit")
    print("==========================")

    choice = int(input("\nEnter your choice : "))

    if choice == 1:
        transcation.add_income()
    elif choice == 2:
        transcation.add_expense()
    elif choice == 3:
        print("You selected view transaction.")
    elif choice == 4:
        print("You selected view balance.")
    elif choice == 0:
        print("Thank you for using Expense Tracker.")
        break
    else:
        print("Invalid choice. Please try again")



# PersonalExpenseTracker/

#  data/

#  transactions.json

#  categories.json

#  budgets.json


#  src/

#  main.py

#  transaction.py

#  tracker.py

#  reports.py

#  storage.py

#  api.py

#  ai_assistant.py


#  tests/

#  test_tracker.py

#  test_storage.py


#  .env

#  .env.example

#  .gitignore

#  requirements.txt

#  README.md