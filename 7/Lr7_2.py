a = input("Введіть текст для шифру: ")
n = int(input("Введіть зсув: "))
b = ""
for i in a:
    b += chr(ord(i) + n)
print("Шифр:", b)
