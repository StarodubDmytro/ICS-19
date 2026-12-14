import math

def calculate(a, b):
    x = a
    while x <= b:
        value = abs(-x ** 2 + 6)
        if value != 0:
            y = 5 * abs(math.log(value))
            print("x =", round(x, 1), " y =", y)
        x = round(x + 0.1, 1)

a = float(input("початок: "))
b = float(input("кінець: "))
calculate(a, b)
