class Estudiante:
    def __init__(self, nombre, id_estudiante):
        self.nombre = nombre
        self.id_estudiante = id_estudiante
        self.calificaciones = []

    def agregar_calificacion(self, calificacion):
        if 0 <= calificacion <= 100:
            self.calificaciones.append(calificacion)
            return f"Calificación {calificacion} agregada a {self.nombre}."
        return "Calificación inválida. Debe estar entre 0 y 100."

    def obtener_promedio(self):
        if not self.calificaciones:
            return "El estudiante aún no tiene calificaciones."
        return sum(self.calificaciones) / len(self.calificaciones)

    def mostrar_info(self):
        promedio = self.obtener_promedio()
        return f"Estudiante: {self.nombre} (ID: {self.id_estudiante}) | Calificaciones: {self.calificaciones} | Promedio: {promedio}"

estudiante1 = Estudiante("Ana García", "E101")
print(estudiante1.mostrar_info())
print(estudiante1.agregar_calificacion(85))
print(estudiante1.agregar_calificacion(90))
print(estudiante1.agregar_calificacion(78))
print(estudiante1.agregar_calificacion(105))
print(estudiante1.mostrar_info())
print(f"Promedio: {estudiante1.obtener_promedio()}")
