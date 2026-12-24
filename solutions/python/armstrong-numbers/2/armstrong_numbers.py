
"""Modulo para validar numeros armstrong"""
def is_armstrong_number(numero):
    """Validar si un numero ingresado es un numero armstrong"""
    cantidad_digitos = len(str(numero))
    total = 0
    for digito in str(numero):
        digito_int = int(digito)
        total = total + digito_int**cantidad_digitos

    return total == numero



    

    

    
    
