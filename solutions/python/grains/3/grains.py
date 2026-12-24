"""Modulo para relaizar calculos de granos en un tablero de ajedrez"""

def square(number):
    """Función para calcular la cantidad de granos de una casilla"""
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")

    return 2**(number-1)

    

def total():
    """Función para calcular el total de granos en un tablero de ajedrez"""
    contador = 1
    acumulado = 0
    grano_actual = 0
    while contador <= 64:

        grano_actual =  2**(contador-1)

        acumulado = acumulado + grano_actual
        
        contador += 1

    return acumulado
