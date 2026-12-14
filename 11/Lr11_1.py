f = open("slovn.txt", "r", encoding="utf-8")
d = {}
for line in f:
    a, b = line.strip().split(" - ")
    d[a] = b
f.close()
word = input("Введіть слово англійською: ").lower()
if word in d:
    print("Переклад:", d[word])
else:
    print("Такого слова немає у словнику")
