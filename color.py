nombre = input("Introduce tu nombre: ")
colores = ["rojo", "verde", "azul", "amarillo"]
print(f"Hola {nombre}, colores disponibles:", colores)
eleccion = input("Elige un color: ")
if eleccion in colores:
    print(f"{nombre}, elegiste: {eleccion}")
else:
    print("Color no valido")