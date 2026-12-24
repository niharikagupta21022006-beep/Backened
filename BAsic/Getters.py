class BankAccount:
    def __init__(self,balance):
        self.balance =balance


        
        
    @property
    def balance(self):
            return self.__balance

    @balance.setter
    def balance(self,amount):
        if amount >= 0:
            self.__balance = amount

        else:
            raise ValueError("Balance cannot be negative")

account = BankAccount(10000)

print(account.balance)  # 10000

account.balance = 5000
print(account.balance)  # 5000

account.balance = -1000  # ValueError

    