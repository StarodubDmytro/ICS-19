import math

a = float(input("Введіть мін значення x:"))
b = float(input("Введіть макс значення x:"))
h = float(input("Введіть крок між x:"))

A = []
x = a
while x <= b:
    y = math.sqrt(abs(x)) + (x ** (1/3)) + abs(x) ** (1/4)
    A.append(round(y, 4))
    x += h
print("Список A:", A)
B = sorted(A, reverse=True)[:4]
print("Список B:", B)
