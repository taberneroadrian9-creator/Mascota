import random

class mascota:
    def __init__(self, nombre):
        self.nombre = nombre
        self.energia = 50
        self.hambre = 50
    def comer(self):
        cantidad = random.randint(10, 25)
        self.hambre -= cantidad
        if self.hambre < 0:
            self.hambre = 0
        print(f"{self.nombre} ha comido. Su hambre se ha reducido en {cantidad}")
    def jugar(self):
        if self.energia >= 20:
            self.energia = self.energia - 20
            self.hambre = self.hambre + 15
            print("Energia:", self.energia, "\nHambre:", self.hambre)
        else:
            print(f"{self.nombre} está muy cansado para jugar")
    def estado(self):
        print(self.nombre)
        print(self.hambre)
        print(self.energia)

mi_mascota = input("Dime un nombre para tu mascota:\n")
eleccion = int(input("Selecciona una opción: \n1. Comer \n2. Jugar \n3. Estado \n4. Salir"))
M = mascota(mi_mascota)

while True:
    if eleccion == 1:
        M.comer()
        eleccion = int(input("Selecciona otra opción (1, 2, 3, 4)"))
    elif eleccion == 2:
        M.jugar()
        eleccion = int(input("Selecciona otra opción (1, 2, 3, 4)"))
    elif eleccion == 3:
        M.estado()
        eleccion = int(input("Selecciona otra opción (1, 2, 3, 4)"))
    elif eleccion == 4:
        print("Adiós")
        break
    else:
        print("Selecciona una opción válida")
        eleccion = int(input("Selecciona otra opción (1, 2, 3, 4)"))