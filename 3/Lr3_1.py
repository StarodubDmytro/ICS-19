a = int(input("Введіть кут основи:"))
b = a
c = []
if 0 < a <= 90:
    c = 180-a-b
    print(c)
else:
    print("Помилка: неможлива фігура")
