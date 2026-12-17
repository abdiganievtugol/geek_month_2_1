class Money:
    def __init__(self, value,currency):
        self.value = value
        self.currency = currency
    def __add__(self, other):
        if self.currency == other.currency:
            return self.value + other.value
        else:
            return "another currency"
user = Money(1,"som")
uer2 = Money(2,"USD")
d=user+uer2
print(d)

