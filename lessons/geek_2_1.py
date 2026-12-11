class Hero:
    #Конструктур каласаа
    def __init__(self,name,lvl,hp):
        self.name = name
        self.lvl = lvl
        self.hp = hp
    def rest(self):
        return f"{self.name} Отдыхает"
kirito = Hero("Kirito",1,100)
asuna = Hero("Asuna",2,100)
print(kirito.name)
print(asuna.name)
print(asuna.rest())
print(kirito.rest())