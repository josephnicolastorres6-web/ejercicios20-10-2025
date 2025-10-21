PLUGINS = {}

def plugin(nombre):
    def decorador(func):
        PLUGINS[nombre] = func
        print(f"Plugin '{nombre}' registrado.")
        return func
    return decorador

def ejecutar(nombre, *args, **kwargs):
    func = PLUGINS.get(nombre)
    if not func:
        return f"Error: Plugin '{nombre}' no encontrado."
    return func(*args, **kwargs)

@plugin("saludo")
def saludar(nombre):
    return f"Hola {nombre}!"

@plugin("despedida")
def despedir(nombre):
    return f"Adiós {nombre}!"

print(ejecutar("saludo", "Ana"))
print(ejecutar("despedida", "Luis"))
