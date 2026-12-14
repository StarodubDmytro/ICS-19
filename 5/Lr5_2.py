x = int(input("Введіть чотирицифрове число: "))
a = x//1000
b = (x//100)%10
c = (x//10)%10
d = x%10
y = 1
if a%2 != 0:
    y = y*a
if b%2 != 0:
    y = y*b
if c%2 != 0:
    y = y*c
if d%2 != 0:
    y = y*d
print(y)
