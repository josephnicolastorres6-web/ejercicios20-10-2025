class Empleado:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario

    def get_salario_anual(self):
        return self.salario * 12

class Gerente(Empleado):
    def __init__(self, nombre, salario, departamento):
        super().__init__(nombre, salario)
        self.departamento = departamento

    def calcular_bonus(self):
        return self.salario * 0.15

class Desarrollador(Empleado):
    def __init__(self, nombre, salario, lenguaje):
        super().__init__(nombre, salario)
        self.lenguaje = lenguaje

    def calcular_bonus(self):
        return self.salario * 0.10

g = Gerente("Laura", 4000, "IT")
d = Desarrollador("Carlos", 3000, "Python")
print(f"Bonus gerente: ${g.calcular_bonus()}")
print(f"Bonus desarrollador: ${d.calcular_bonus()}")
