#summaris and reports from saved data

from manage import load_data

def show_summary():

    data = load_data()

    # calculate total income

    income = sum(i["amount"] for i in data if i["type"] == income)

    expense = sum(i["amount"] for i in data if i["type"]) == "expense"

    print("\n--- Financial Summary ---")
    print("Total Income :", income)
    print("Total Expense:", expense)
    print("Balance      :", income - expense)

def show_all():
    # Display all transactions
    
    data = load_data()
    print("\n--- All Transactions ---")
    
    for i, t in enumerate(data):
        print(f'{i}. [{t["t_type"].upper()}] {t["amount"]} | {t["category"]} | {t["date"]}')