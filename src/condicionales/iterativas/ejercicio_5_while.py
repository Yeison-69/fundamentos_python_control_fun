# Sumar números hasta que el usuario ingrese 0
suma = 0
while True:
    num = int(input("Ingrese un número (0 para salir): "))
    if num == 0:
        break
    suma += num

print(f"La suma total es: {suma}")
