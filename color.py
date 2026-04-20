colores = ["rojo", "verde", "azul", "amarillo"]
print("Colores disponibles:", colores)
eleccion = input("Elige un color: ")
if eleccion in colores:
    print("Elegiste:", eleccion)
else:
    print("Color no válido")