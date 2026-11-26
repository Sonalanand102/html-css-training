# that getters retrieve a value, while setters update it after applying validation.

# @property defines a getter.
# @balance.setter defines a setter.
# We can access and update the balance using normal attribute syntax.
# Validation happens internally.

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance1(self):
        return self.__balance
    
    @balance1.setter
    def balance1(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Balance cannot be negative")


account = BankAccount(5000)

print(account.balance1)

account.balance1 = 8000

print(account.balance1)

account.balance1 = -1000