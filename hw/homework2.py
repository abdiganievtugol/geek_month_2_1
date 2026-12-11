import random
class Hero:
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength
    def great(self):
        print(f"{self.name} выводит приветствие")
    def attack(self):
        print(f"{self.name} герой наносит удар")
    def rest(self):
        print(f"{self.name} герой отдыхает и восстанавливает здоровье")
class Warrior(Hero):
    def __init__(self, name, level, health, strength,stamina):
        super().__init__(name,level,health,strength)
        self.stamina = stamina
    def attack(self):
        print(f"{self.name} Воин атакует мечом!")
class Mage(Hero):
    def __init__(self, name, level, health, strength,mana):
        super().__init__(name,level,health,strength)
        self.mana = mana
    def attack(self):
        print(f"{self.name} Маг кастует заклинание!")
class Assassin(Hero):
    def __init__(self, name, level, health, strength,stealth):
        super().__init__(name, level, health, strength)
        self.stealth = stealth
    def attack(self):
        print(f"{self.name} Ассасин атакует из-под тишка!")
warrior = Warrior("Naruto",1,5,5,7)
assassin=Assassin("Sasuke", 3,4,5,6)
mage=Mage("Samuke",1,5,5,7)
print("Выберите героя:")
print("Warrior / Mage / Assassin")
a = input()
if a=="Warriojr":



