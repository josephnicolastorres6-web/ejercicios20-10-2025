def funcion_flexible(*args, **kwargs):
    print("Argumentos posicionales:", args)
    print("Argumentos nombrados:", kwargs)

funcion_flexible(1, 2, 3, nombre="Ana", edad=25, ciudad="Bogotá")
