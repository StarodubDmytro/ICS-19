import math

a = int(input("Введіть мін значення x:"))
b = int(input("Введіть макс значення x:"))
h = int(input("Введіть крок між x:"))

for x in range(a, b+1, h):
    y = math.sqrt(abs(x)) + (x ** (1/3)) + abs(x) ** (1/4)
    print(f"x = {x}, y = {y:.4f}")
