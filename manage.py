import json
from src.transaction import Transaction

FILE = "data/finance.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return[]

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent =4)

def add_transactiom(type, amount, category, note = ""):

    data = load_data()
    t = Transaction(type, amount, category, note)  #create new transaction
    data.append(t.dict())   #add to list
    save_data(data) 