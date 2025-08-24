# Conversión con docstring
def convertir_celsius_a_fahrenheit(c):
    """
    Convierte grados Celsius a Fahrenheit.
    
    Parámetros:
    c (float): Grados Celsius.
    
    Retorna:
    float: Grados Fahrenheit.
    """
    return (c * 9/5) + 32

print("30°C =", convertir_celsius_a_fahrenheit(30), "°F")
