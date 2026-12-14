import random

N = int(input("Введіть макс число: "))
A = []
for i in range(5):
    row = []
    for j in range(7):
        row.append(random.randint(1, N))
    A.append(row)
B = []
for x in A[0]:
    if x in A[4] and x not in B:
        B.append(x)
print("Матриця:")
for row in A:
    print(row)
print("Спільні числа:", B)
