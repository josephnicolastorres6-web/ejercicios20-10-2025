class Empleado:
    def __init__(self, nombre, puesto, salario_mensual):
        self.nombre = nombre
        self.puesto = puesto
        self.salario_mensual = salario_mensual

    def obtener_salario_anual(self):
        return self.salario_mensual * 12

    def aplicar_aumento(self, porcentaje):
        if 0 < porcentaje <= 100:
            aumento = self.salario_mensual * (porcentaje / 100)
            self.salario_mensual += aumento
            return f"Salario aumentado en {porcentaje}%. Nuevo salario: ${self.salario_mensual:.2f}."
        return "El porcentaje de aumento debe estar entre 0 y 100."

    def mostrar_info(self):
        return f"Empleado: {self.nombre} | Puesto: {self.puesto} | Salario Mensual: ${self.salario_mensual:.2f}"

empleado1 = Empleado("Carlos Ruiz", "Desarrollador", 3000)
print(empleado1.mostrar_info())
print(empleado1.aplicar_aumento(10))
print(empleado1.mostrar_info())
