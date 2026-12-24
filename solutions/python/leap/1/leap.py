"""Modulo de años bisistos"""
def leap_year(year):
    """Funcion que recibe un año y determina si es bisiesto
    """
    bisiesto = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

    return bisiesto
