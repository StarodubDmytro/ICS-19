a = input("Введіть рядок українською мовою: ").lower()
gol = set("аеєиіїоуюя")
prig = set("бвгґджзйклмнпрстфхцчшщ")
b = [i for i in a if i in gol]
c = [i for i in a if i in prig]
print("Кількість голосних:", len(b))
print("Кількість приголосних:", len(c))
print("Унікальних голосних:", len(set(b)))
print("Унікальних приголосних:", len(set(c)))
