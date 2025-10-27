"""
Модуль квадрата: площадь и периметр.

Примеры:
>>> area(10)
100
>>> perimeter(20)
80
"""

def area(a: float) -> float:
    """
    Площадь квадрата со стороной a: S = a².

    Пример:
    >>> area(10)
    100
    """
    return a * a

def perimeter(a: float) -> float:
    """
    Периметр квадрата со стороной a: P = 4a.

    Пример:
    >>> perimeter(20)
    80
    """
    return 4 * a
