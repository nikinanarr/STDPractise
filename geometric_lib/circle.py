"""
Модуль круга: площадь и периметр (длина окружности).

Примеры:
>>> round(area(2), 12)
12.566370614359
>>> round(perimeter(10), 14)
62.83185307179586
>>> round(perimeter(0.5), 12)
3.14159265359
"""
from math import pi

def area(r: float) -> float:
    """
    Площадь круга с радиусом r: S = πr².

    Пример:
    >>> round(area(2), 12)
    12.566370614359
    """
    return pi * r * r

def perimeter(r: float) -> float:
    """
    Периметр (длина окружности) круга с радиусом r: P = 2πr.

    Примеры:
    >>> round(perimeter(10), 14)
    62.83185307179586
    >>> round(perimeter(0.5), 12)
    3.14159265359
    """
    return 2 * pi * r
