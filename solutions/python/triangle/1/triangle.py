"""Módulo de comprobación triangulos"""

def valid_triangle(sides):
    """Validar que sea un triangulo"""

    a,b,c = sides

    return (a > 0 and b > 0 and c > 0) and (a + b >= c and b + c >= a and a + c >= b)
     

def equilateral(sides):
    """Triangulo equilatero"""
    a,b,c = sides
    return valid_triangle(sides) and (a == b and b == c)

def isosceles(sides: list):
    """triangulo isosceles"""
    a,b,c = sides
    return valid_triangle(sides) and (a == b or b == c or a == c)


def scalene(sides):
    """triangulo escaleno"""
    a,b,c = sides
    return valid_triangle(sides) and (a != b and b != c and a != c)
