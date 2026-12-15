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

    print(f"\n{'======== Income Transaction ========':^65}\n")

    if not transactions["INCOME"]:
        print("No income transactions found.")

    else:
        print(f"{'Id':<5}{'Category':<15}{'Amount':<10}{'Date':<15}{'Description':<20}\n")
        for index, item in enumerate(transactions["INCOME"], start=1):
            print(f"{index:<5}{item["category"]:<15}{item['amount']:<10}{item['date']:<15}{item['description']:<20}")


    print(f"\n{'======== Expense Transaction ========':^65}\n")

    if not transactions["EXPENSE"]:
        print("No expense transactions found.")

    else:
        print(f"{'Id':<5}{'Category':<15}{'Amount':<10}{'Date':<15}{'Description':<20}\n")
        for index, item in enumerate(transactions["EXPENSE"], start=1):
            print(f"{index:<5}{item["category"]:<15}{item['amount']:<10}{item['date']:<15}{item['description']:<20}")

    print("\n=========================================\n")

view_transactions()