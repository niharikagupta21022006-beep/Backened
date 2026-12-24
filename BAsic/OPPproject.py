from abc import ABC,abstractmethod

class BankAccount(ABC):
    def __init__(self,name,balance):
        self.name = name

        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        else:
            self.__balance = balance

    def get_balance(self):
        return self.__balance

    @abstractmethod
    def withdraw(self,amount):
        pass

    def deduct_balance(self,amount):
        if amount <= 0:
            raise ValueError("amount cannot be negative")

        else:
            self.__balance -= amount

    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successfully")

        else:
            print("Invalid deposit amount")

class SavingsAccount(BankAccount):
    def __init__(self,name,balance):
        super().__init__(name,balance)


    def withdraw(self,amount):
        if amount>0 and amount <= self.get_balance():
            self.deduct_balance(amount)
        
        else:
            print("NO withdrawl")

class CurrentAccount(BankAccount):
    def __init__(self,name,balance,overdraft_limit):

        if overdraft_limit < 0:
            raise ValueError("overdradt_limit cannot be negative")

        else:

            self.overdraft_limit = overdraft_limit
            super().__init__(name,balance)

    def withdraw(self,amount):
        if amount >0 and amount <= (self.get_balance() + self.overdraft_limit):
            self.deduct_balance(amount)
            print("Withdrawl allowed")

        else:
            print("Invalid withdrawl")

account1 = SavingsAccount("Niharika",10000)
account2 = CurrentAccount("Rahul",5000,2000)

accounts = [account1,account2]

for account in accounts:
    account.withdraw(6000)
    print(account.name)
    print(account.get_balance())

account = CurrentAccount("Rahul", 5000, 2000)
account.withdraw(6000)
account.deposit(3000)