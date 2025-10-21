class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.velocidad = 0

    def acelerar(self, incremento):
        self.velocidad += incremento
        return f"{self.marca} {self.modelo} acelera a {self.velocidad} km/h."

class Auto(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    def abrir_puertas(self):
        return f"El {self.marca} {self.modelo} abre sus {self.puertas} puertas."

class Moto(Vehiculo):
    def __init__(self, marca, modelo, tipo):
        super().__init__(marca, modelo)
        self.tipo = tipo

    def hacer_caballito(self):
        return f"La moto {self.marca} {self.modelo} hace un caballito!"

auto = Auto("Toyota", "Corolla", 4)
moto = Moto("Honda", "CBR500R", "Deportiva")
print(auto.acelerar(30))
print(moto.hacer_caballito())
