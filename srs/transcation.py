import json
from datetime import datetime
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CATEGORY_FILE = os.path.join(BASE_DIR, "..", "data", "category.json")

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

    date = datetime.now().date().strftime("%d-%m-%Y")

    print(category, amount, date, description)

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

    date = datetime.now().date().strftime("%d-%m-%Y")

    print(category, amount, date, description)

# "id": 1,
#         "amount": 450,
#         "type": "EXPENSE",
#         "category": "Food",
#         "date": "2026-12-12",
#         "description": "Dinner with friends"