import math
x=float(input("Введіть x:"))
top = (x+x**2+x**3+math.sin(x))**(1/3)
bot = 2.27*math.log(abs(x + 100))
res = top / bot

print(f"{res:.4f}")
