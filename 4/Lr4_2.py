import math
a = float(input("Введіть a:"))
b = float(input("Введіть b:"))
t = float(input("Введіть t:"))

if t+b<0:
    print("Помилка: від'ємне число під коренем")
else:
    R = 8.81*t*a+math.asin(math.cos(a+b))+math.sqrt(t+b)
    print(R)
