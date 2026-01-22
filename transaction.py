from datetime import datetime
class Transaction:
    def __init__(self, type, amount, category, note = "" ):
        self.type = type
        self.amount = amount
        self.category = category
        self.note = note
        self.date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        

    def dict(self):
        return self.__dict__