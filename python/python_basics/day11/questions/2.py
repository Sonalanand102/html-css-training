# Problem statement:

# Create a bank account class that stores the account holder's name and opening balance. 
# The class should provide methods to deposit money, withdraw money and display the current balance.

# Expected behaviour:
# - Create an account with ₹5,000.
# - Deposit ₹2,000.
# - Withdraw ₹1,500.
# - Display the remaining balance.

class BankAccount:

    def __init__(self, holder_name, opening_balance):
        self.holder_name = holder_name
        self.bank_balance = opening_balance


    def deposite_money(self, money_deposit):
        self.bank_balance += money_deposit

    def money_withdrawn(self, money_withdraw):
            if money_withdraw <= 0:
                 print("Invalid amount")
            elif money_withdraw > self.bank_balance:
                 print("insufficient balance.")
            else:
                self.bank_balance -= money_withdraw

    def display_balance(self):
         return self.bank_balance


user1 = BankAccount("Rahul", 5000)

bank_balance = user1.display_balance()
print(f"1 Your current bank balance is : {bank_balance}")

user1.deposite_money(2000)

bank_balance = user1.display_balance()
print(f"2 Your current bank balance is : {bank_balance}")

user1.money_withdrawn(8000)

bank_balance = user1.display_balance()
print(f"3 Your current bank balance is : {bank_balance}")
