rates = {
   "KGS": 1,
   "USD": 89,
   "EUR": 96,
   "RUB": 1.2
}
class Money:
    def __init__(self,amount,currency):
        self.amount = amount
        self.currency = currency
    def to_kgs(self):
        return Money(self.amount * rates[self.currency],self.currency)
    def __add__(self,other):
        left = self.to_kgs()
        right = other.to_kgs()
        return Money(left.amount + right.amount,"KGS")
    def __sub__(self,other):
        left = self.to_kgs()
        right = other.to_kgs()
        return Money(left.amount - right.amount,"KGS")
    def __mul__(self,other):
        left = self.to_kgs()
        return Money(left.amount * other,"KGS")
    def __truediv__(self,other):
        left = self.to_kgs()
        return Money(left.amount / other,"KGS")
    def __str__(self):
        return f"{self.amount} {self.currency}"

money1 = Money(100, "USD")
money2 = Money(5000, "KGS")
print(money1+money2)






