import random

N = int(input("Введіть макс  число: "))
A = [random.randint(0, N) for i in range(4)]
B = [random.randint(0, N) for i in range(18)]
C = []
for x in B:
    if x not in A:
        C.append(x)
print("Масив A:", A)
print("Масив B:", B)
print("Масив C:", C)
