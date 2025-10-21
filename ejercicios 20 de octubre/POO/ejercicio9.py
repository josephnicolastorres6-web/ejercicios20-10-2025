class Rectangulo:
    def __init__(self, largo, ancho):
        if largo > 0 and ancho > 0:
            self.largo = largo
            self.ancho = ancho
        else:
            raise ValueError("El largo y el ancho deben ser positivos.")

    def calcular_area(self):
        return self.largo * self.ancho

    def calcular_perimetro(self):
        return 2 * (self.largo + self.ancho)

rect1 = Rectangulo(10, 5)
print(f"Área: {rect1.calcular_area()} | Perímetro: {rect1.calcular_perimetro()}")
