from manage import add_transaction #show_summary, show all
from report import show_summary, show_all

while True:
    print("\n Personal Finance Manager . :")
    print("1. Add income ")
    print("2. Add expense ")
    print("3. View all Transaction ")
    print("4. View summary")
    print("5. Exit ")

    choice = input(" select an option. ")

    if choice ==  "1":

        amt = float(input("Enter amount : "))
        cat = input("Enter category : ")
        note = input("Enter note : ")
        add_transaction("income", amt, cat, note)
        print("Income added successfully")
    elif choice == "2":
        # Take expense details from user
        amt = float(input("Enter amount: "))
        cat = input("Enter category: ")
        note = input("Enter note: ")
        add_transaction("expense", amt, cat, note,)
        print("Expense added successfully")

    elif choice == "3":
        # Show all records
        show_all()

    elif choice == "4":
        # Show financial summary
        show_summary()

    elif choice == "5":
        # Exit program
        print("Thank you for using Finance Manager")
        break
    else:
        print("Invalid option, try again")