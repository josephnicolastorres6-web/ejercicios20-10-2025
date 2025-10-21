def evaluar(nombre, nota):
    if nota >= 6:
        return f"{nombre} aprobado"
    else:
        return f"{nombre} reprobado"

# Pruebas
print(evaluar("Ana", 8))
print(evaluar("Luis", 5))
print(evaluar("María", 6))
print(evaluar("Carlos", 4.5))
