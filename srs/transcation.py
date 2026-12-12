import json
from datetime import datetime
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CATEGORY_FILE = os.path.join(BASE_DIR, "..", "data", "category.json")
TRANSACTION_FILE = os.path.join(BASE_DIR, "..", "data", "transactions.json")

#================================================================================


def add_to_json(type, category, amount, description):
    new_transaction = {
        "category": category,
        "amount": amount,
        "date": datetime.now().date().strftime("%d-%m-%Y"),
        "description": description
    }

    try:
        with open(TRANSACTION_FILE, "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("\n**** Transaction file is not available ****\n")
        return
    except json.JSONDecodeError:
        print("\n**** Invalid transaction error ****\n")

    data[0]["transactions"][type].append(new_transaction)

    with open(TRANSACTION_FILE, "w") as file:
        json.dump(data, file, indent=4)

#==============================================================================================

def add_expense():
    try:
        with open(CATEGORY_FILE, "r") as file:
            categories = json.load(file)
    except Exception as e:
        print(str(e))

    print("\n==========================")
    print("Available Categories : \n")
    for i in categories[0]["ExpenseCategory"]:
        print(f" # {i}")


    category = str(input("\nEnter a category : "))
    amount = float(input("Enter the amount : "))
    description = str(input("Enter a description : "))

    add_to_json("EXPENSE", category, amount, description)

    print("\nExpense added successfully.\n")


#==============================================================================================


def add_income():
    try:
        with open(CATEGORY_FILE, "r") as file:
            categories = json.load(file)
    except Exception as e:
        print(str(e))

    print("\n==========================")
    print("Available Categories : \n")
    for i in categories[0]["IncomeCategory"]:
        print(f" # {i}")


    category = str(input("\nEnter a category : "))
    amount = float(input("Enter the amount : "))
    description = str(input("Enter a description : "))

    add_to_json("INCOME", category, amount, description)

    print("\nIncome added successfully.\n")

add_income()


# {
#                     "category": "Food",
#                     "amount": 450,
#                     "date": "2026-12-12",
#                     "description": "Dinner with friends"
#                 }
