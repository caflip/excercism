def is_armstrong_number(numero):
    cantidad_digitos = len(str(numero))
    total = 0
    for digito in str(numero):
        digito_int = int(digito)
        total = total + digito_int**cantidad_digitos

    if total == numero:
        return True
    else:
        return False


    

    

    
    
