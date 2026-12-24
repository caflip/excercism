"""modulo para sacar la conjetura de Collatz"""
def steps(number):
    """
        Funcion quue recibe un entero positivo y calcula la cantidad de pasos para llegar a 1
    """

    if number <= 0:
        raise ValueError("Only positive integers are allowed")

    contador = 0
    numero_siguiente = number

    while numero_siguiente != 1:

        if numero_siguiente % 2 == 0:
            numero_siguiente = numero_siguiente//2
        else:
            numero_siguiente = (numero_siguiente*3)+1

        contador += 1

    return contador

        
