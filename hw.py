transactions = []

def add_transaction(type_, amount):
    transactions.append({"type": type_, "amount": amount})

def show_balance():
    balance = 0
    for t in transactions:
        if t["type"] == "income":
            balance += t["amount"]
        else:
            balance -= t["amount"]
    print(f"Current Balance: ${balance:.2f}")

def show_history():
    print("\nTransaction History:")
    for t in transactions:
        print(f"{t['type'].capitalize()}: ${t['amount']:.2f}")

# Main loop
while True:
    print("\n1. Add Income")
    print("2. Add Expense")
    print("3. Show Balance")
    print("4. Show Transaction History")
    print("5. Exit")
    choice = input("Choose an option: ")

    if choice == '1':
        amt = float(input("Enter income amount: "))
        add_transaction("income", amt)
    elif choice == '2':
        amt = float(input("Enter expense amount: "))
        add_transaction("expense", amt)
    elif choice == '3':
        show_balance()
    elif choice == '4':
        show_history()
    elif choice == '5':
        break
    else:
        print("Invalid option.")