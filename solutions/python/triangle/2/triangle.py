"""Módulo de comprobación triangulos"""

def valid_triangle(sides):
    """Validar que sea un triangulo"""

    lado_a,lado_b,lado_c= sides

    return (lado_a > 0 and lado_b > 0 and lado_c > 0) and (lado_a + lado_b >= lado_c and lado_b + lado_c >= lado_a and lado_a + lado_c >= lado_b)
     

def equilateral(sides):
    """Triangulo equilatero"""
    return valid_triangle(sides) and (sides[0] == sides[1] and sides[1] == sides[2])

def isosceles(sides: list):
    """triangulo isosceles"""
    return valid_triangle(sides) and (sides[0] == sides[1] or sides[1] == sides[2] or sides[0] == sides[2])


def scalene(sides):
    """triangulo escaleno"""
    return valid_triangle(sides) and (sides[0] != sides[1] and sides[1] != sides[2] and sides[0] != sides[2])
