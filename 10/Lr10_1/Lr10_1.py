with open("nomera.txt", "r", encoding="utf-8") as f:
    nomera = f.read().split(".")
kyiv = []
lviv = []
four = []
for a in nomera:
    a = a.strip()
    if a.startswith("AI") or a.startswith("KA"):
        kyiv.append(a)
    if a.startswith("BC"):
        lviv.append(a)
    if len(a) > 2 and a[2] == "4":
        four.append(a)
with open("kyiv.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(kyiv))
with open("lviv.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lviv))
with open("four.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(four))

