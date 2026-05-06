# Автор: Ирина Тетенова

import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    # TODO: не реализовано
    return None

def divide(a, b):
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b

def sqrt(x):
    if x < 0:
        raise ValueError("Квадратный корень из отрицательного числа невозможен")
    return math.sqrt(x)

if __name__ == "__main__":
    print("Простой калькулятор запущен.")
    print(f"2 + 2 = {add(2, 2)}")
