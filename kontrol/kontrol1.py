class Hero:
    def __init__(self, name, lvl, hp):
        self.name = name
        self.lvl = lvl
        self.hp = hp
    def action(self):
        return f"{self.name} готов к бою!"
class MageHero(Hero):
    def __init__(self, name, lvl, hp,mp):
        super().__init__(name,lvl,hp)
        self.mp = mp
    def action(self):
        return f"Маг {self.name} кастует заклинание! MP: {self.mp}"

class WarriorHero(MageHero):
    def action(self):
        return f"Воин {self.name} рубит мечом! Уровень: {self.lvl}"

class BankAccount:
    bank_name = "Simba"
    def __init__(self,hero,balance,password):
        self.hero = hero
        self._balance = balance
        self.__password = password

    def action(self,password):
        self.__password == password
    def full_info(self):
        pass
    def get_bank_name(self):
        return self.bank_name
    def bonus_for_level(self):
        return self.hero.vlv*10
    def __str__(self):
        return f"{self.hero.name} | Баланс: {self.hero._balance} SOM"
    def __add__(self,other):
        if type(self.hero)==type(other.hero):
            return self.hero._balance + other.hero._balance
        else:
            return 0
    def __eq__(self,other):
        pass



