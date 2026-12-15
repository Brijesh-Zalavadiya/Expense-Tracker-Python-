import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CATEGORY_FILE = os.path.join(BASE_DIR, "..", "data", "category.json")
TRANSACTION_FILE = os.path.join(BASE_DIR, "..", "data", "transactions.json")

def view_transactions():
    try:
        with open(TRANSACTION_FILE, "r") as file:
            data = json.load(file)

    except FileNotFoundError:
        print("**** Transaction file not found ****")
        return

    except json.JSONDecodeError:
        print("**** Invalid transaction JSON ****")
        return

    transactions = data[0]["transactions"]

    print("\n=========================================")

    print("\n======== Income Transaction =======\n")

    if not transactions["INCOME"]:
        print("No income transactions found.")

    else:
        for index, item in enumerate(transactions["INCOME"], start=1):
            print(f"\nTransaction: {index}")
            print(f"Category: {item['category']}")
            print(f"Amount: ₹{item['amount']}")
            print(f"Date: {item['date']}")
            print(f"Description: {item['description']}")


    print("\n======== Expense Transaction =======\n")

    if not transactions["EXPENSE"]:
        print("No expense transactions found.")

    else:
        for index, item in enumerate(transactions["EXPENSE"], start=1):
            print(f"\nTransaction: {index}")
            print(f"Category: {item['category']}")
            print(f"Amount: ₹{item['amount']}")
            print(f"Date: {item['date']}")
            print(f"Description: {item['description']}")

    print("\n=========================================\n")

view_transactions()