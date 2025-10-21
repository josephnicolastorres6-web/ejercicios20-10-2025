def suma(*args):
    return sum(args)

def multiplicar(*args):
    resultado = 1
    for n in args:
        resultado *= n
    return resultado

def promedio(*args):
    if len(args) == 0:
        return 0
    return sum(args) / len(args)

print("Suma:", suma(1, 2, 3, 4, 5))
print("Multiplicación:", multiplicar(2, 3, 4))
print("Promedio:", promedio(10, 20, 30))
