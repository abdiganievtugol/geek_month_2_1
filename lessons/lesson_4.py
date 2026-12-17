class Money:
    def __init__(self, value, currency):
        self.value = value
        self.currency = currency

    def __add__(self, other):
        if self.currency == other.currency:
            return self.value + other.value
        else:
            print("Error in addition")

