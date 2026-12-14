import random

def calculate_sum(a, b, c):
    return a + b + c
n = int(input("Введіть кількість кидань: "))

max_sum = 0
for i in range(n):
    a = random.randint(1, 6)
    b = random.randint(1, 6)
    c = random.randint(1, 6)
    
    s = calculate_sum(a, b, c)

    print("Кидання:", i + 1)
    print("Кубики:", a, b, c)
    print("Сума:", s)
    if s > max_sum:
        max_sum = s

print("Найбільше число, яке випало:", max_sum)
