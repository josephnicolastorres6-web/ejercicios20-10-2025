class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hacer_sonido(self):
        return "Un animal hace un sonido."

class Perro(Animal):
    def __init__(self, nombre, raza):
        super().__init__(nombre)
        self.raza = raza

    def hacer_sonido(self):
        return "Guau, guau!"

class Gato(Animal):
    def __init__(self, nombre, color):
        super().__init__(nombre)
        self.color = color

    def hacer_sonido(self):
        return "Miau, miau."

perro = Perro("Fido", "Golden Retriever")
gato = Gato("Garfield", "Naranja")
print(perro.hacer_sonido())
print(gato.hacer_sonido())
