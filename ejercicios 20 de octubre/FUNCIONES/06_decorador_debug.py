def debug(func):
    def wrapper(*args, **kwargs):
        print(f"Llamando a {func.__name__} con args={args}, kwargs={kwargs}")
        resultado = func(*args, **kwargs)
        print(f"{func.__name__} devolvió {resultado}")
        return resultado
    return wrapper

@debug
def sumar(a, b):
    return a + b

@debug
def saludar(nombre):
    return f"Hola {nombre}!"

sumar(5, 3)
saludar("Ana")
