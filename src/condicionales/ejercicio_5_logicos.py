# Validar si una persona puede votar
edad = int(input("Ingrese su edad: "))
tiene_cedula = input("¿Tiene cédula registrada? (s/n): ")

if edad >= 18 and tiene_cedula.lower() == "s":
    print("Puede votar ")
else:
    print("No puede votar ")
