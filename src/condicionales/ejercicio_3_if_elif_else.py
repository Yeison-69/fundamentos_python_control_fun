# Clasificar una nota
nota = int(input("Ingrese la nota (0-100): "))

if nota >= 60:
    print("Aprobado ")
elif nota >= 40:
    print("Recuperación ")
else:
    print("Reprobado ")
