class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"{self.owner} withdrew {amount}")
        else:
            print("Insufficient funds")

    def balances(self):
        return self.balance

account = BankAccount("Erick",80000)
account.deposit(30000)
account.withdraw(1000)
print("Balance", account.balances())


account2 = BankAccount("Peter",8000)
account2.deposit(300)
account2.withdraw(1000)
print("Balance", account2.balances())