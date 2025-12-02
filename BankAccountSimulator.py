class BankAccount:
    def __init__(self, name, accnum):
        self.name = name
        self.accnum = accnum
        self.balance = 0

    def deposit(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance = self.balance - amount
            print("Withdrawn:", amount)
        else:
            print("Not enough balance or invalid amount")

    def withdraw_with_fee(self, amount, fee):
        total = amount + fee
        if total <= self.balance and amount > 0:
            self.balance = self.balance - total
            print("Withdrawn:", amount, "with fee:", fee)
        else:
            print("Cannot withdraw, check amount or fee")

    def show_balance(self):
        print("Balance now is:", self.balance)


print("=== CAPOTE BANK ACCOUNT SIMULATOR ===")

name = input("Enter your name: ")
acc = input("Enter account number: ")

account = BankAccount(name, acc)

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Withdraw w/ Fee")
    print("4. Show Balance")
    print("5. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        try:
            amt = float(input("Amount to deposit: "))
            account.deposit(amt)
        except:
            print("Please enter numbers only.")

    elif choice == "2":
        try:
            amt = float(input("Amount to withdraw: "))
            account.withdraw(amt)
        except:
            print("Numbers only please.")

    elif choice == "3":
        try:
            amt = float(input("Withdraw amount: "))
            fee = float(input("Fee amount: "))
            account.withdraw_with_fee(amt, fee)
        except:
            print("Enter valid numbers.")

    elif choice == "4":
        account.show_balance()

    elif choice == "5":
        print("Thanks for using the program.")
        break

    else:
        print("Invalid choice.")
