rates = {
   "KGS": 1,
   "USD": 89,
   "EUR": 96,
   "RUB": 1.2
}
class Money:
    def __init__(self,amount,currency: float|int):
        self.amount = amount
        self.currency = currency
    def convert_to_kgs(self):
        for i in list(rates.keys()):
            if i == "KGS":
                only_som=rates[i]
