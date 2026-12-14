import math

a = float(input("Введіть мін значення x:"))
b = float(input("Введіть макс значення x:"))
h = float(input("Введіть крок між x:"))

x = a
while x <= b:
    y = math.sqrt(abs(x)) + (x ** (1/3)) + abs(x) ** (1/4)
    print(f"x = {x}, y = {y:.4f}")
    x += h
