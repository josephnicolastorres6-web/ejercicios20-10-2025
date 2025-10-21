import time
from functools import wraps

def medir_tiempo(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        inicio = time.time()
        resultado = func(*args, **kwargs)
        fin = time.time()
        print(f"{func.__name__} tardó {fin - inicio:.6f} segundos")
        return resultado
    return wrapper

@medir_tiempo
def proceso_lento(n):
    suma = 0
    for i in range(n):
        suma += i ** 2
    return suma

@medir_tiempo
def proceso_medio(n):
    return sum(i ** 2 for i in range(n))

@medir_tiempo
def proceso_rapido(n):
    return (n - 1) * n * (2 * n - 1) // 6

proceso_lento(1000000)
proceso_medio(1000000)
proceso_rapido(1000000)
