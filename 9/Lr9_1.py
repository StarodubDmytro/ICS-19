import random
a = input("Введіть слова через пробіл: ").split()
Alfa = tuple(sorted(a))
random.shuffle(a)
Rand = tuple(a)
print("За алфавітом:", Alfa)
print("У випадковому порядку:", Rand)
