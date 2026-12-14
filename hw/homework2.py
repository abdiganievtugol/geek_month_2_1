import random
class Hero:
    def __init__(self, name, level,health,strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength
    def greet(self):
        print("выводит приветствие")
    def attack(self):
        print(f"{self.name} наносит удар")
    def rest(self):
        print(f"{self.name} герой отдыхает и восстанавливает здоровье")
class Warrior(Hero):
    def __init__(self, name, level,health,strength,stamina):
        super().__init__(name,level,health,strength)
        self.stamina = stamina
    def attack(self):
        print("Воин атакует мечом!")
class Mage(Hero):
    def __init__(self, name, level,health,strength,mana):
        super().__init__(name,level,health,strength)
        self.mana = mana
    def attack(self):
        print("Маг кастует заклинание!")
class Assassin(Hero):
    def __init__(self, name, level,health,strength,stealth):
        super().__init__(name,level,health,strength)
        self.stealth = stealth
    def attack(self):
        print("Ассасин атакует из-под тишка!")
warrior=Warrior("Warrior",10,10,10,10)
mage=Mage("Mage",10,10,10,10)
assassin=Assassin("Asassin",10,10,10,10)
print("choice hero to win")
heroes={
    "warrior":warrior,
    "mage":mage,
    "assassin":assassin
}
print("Warrior/Mage/Assassin\n")
win_against={
    Warrior:Assassin,
    Assassin:Mage,
    Mage:Warrior
}
user_input = input().lower().strip()
if user_input not in heroes:
    print("Error")
else:
    player=heroes[user_input]
    enemy=random.choice(list(heroes.values()))
    player.attack()
    enemy.attack()
    print()
    if type(player) is type(enemy):
        print("draw")
    elif win_against[type(player)] is type(enemy):
        print("You Win")
    else:
        print("You Lose")

test






