a = input("Введіть рядок: ")

b = []
for i in range(len(a)):
    if a[i].isdigit():
        b.append(i)
if len(b) >= 3:
    a = a[:b[0] + 1] + a[b[2]:]
    print("Змінений рядок :", a)
else:
    print("Недостатньо цифр")

