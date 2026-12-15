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

    print("\n====== Income Transaction =====\n")

    

    print("\n====== Expense Transaction =====\n")