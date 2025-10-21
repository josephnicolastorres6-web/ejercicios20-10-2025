alumnos = {}

def agregar(dic, nombre, nota):
    dic[nombre] = nota
    print(f"Alumno {nombre} agregado con nota {nota}")

def mostrar(dic):
    for nombre, nota in dic.items():
        print(f"{nombre}: {nota}")

def mejor_alumno(dic):
    if not dic:
        return None
    return max(dic, key=dic.get)

agregar(alumnos, "Ana", 9)
agregar(alumnos, "Luis", 7)
agregar(alumnos, "Carlos", 8)
agregar(alumnos, "María", 9.5)
agregar(alumnos, "Pedro", 6)

mostrar(alumnos)
print("\nMejor alumno:", mejor_alumno(alumnos))
