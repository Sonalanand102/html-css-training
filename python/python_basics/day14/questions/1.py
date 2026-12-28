# Create a payment system that supports different payment methods, 
# such as UPI, Credit Card and Cash. 
# Each payment method should have its own implementation of pay().

class UPI:

    def pay(self, amount):
        print(f"paid {amount} using UPI.")

class CreditCard:

    def pay(self, amount):
        print(f"paid {amount} using Credit Card.")

class Cash:

    def pay(self, amount):
        print(f"paid {amount} using Cash.")


def process_payment(payment_method, amount):
    payment_method.pay(amount)


upi = UPI()
credit_card = CreditCard()
cash = Cash()

process_payment(upi, 2000)
process_payment(credit_card, 1000)
process_payment(cash, 5000)