class Payment:
    def pay(self):
        print("General Payment")

class CreditCard(Payment):
    def pay(self):
        print("Payment done using Credit Card")
        
class UPI(Payment):
    def pay(self):
        print("Payment done using UPI")
        
        
class NetBanking(Payment):
    def pay(self):
        print("Payment done using NetBanking")
        
c1 = CreditCard()
u1 = UPI()
n1 = NetBanking()

c1.pay()
u1.pay()
n1.pay()