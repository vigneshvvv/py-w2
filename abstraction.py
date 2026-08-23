from abc import ABC, abstractmethod

class payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class CreditCardPayment(payment):
    def pay(self, amount):
        print("paid using creadit card")

class UPIPayment(payment):

    def pay():
        print("paid using UPI")


payment = CreditCardPayment()
payment.pay(1000)

