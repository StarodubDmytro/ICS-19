richky = { "Дніпро": 2201, "Дністер": 1362, "Південний Буг": 806,
           "Сіверський Донець": 1053, "Десна": 1130, "Горинь": 659,
           "Псел": 717, "Західний Буг": 772}

while True:
    print("1 - Додати річку")
    print("2 - Видалити річку")
    print("3 - Вивести словник")
    print("0 - Вихід")
    n = input("Дія:")
    if n == "1":
        name = input("Назва річки: ")
        length = int(input("Довжина річки (км): "))
        richky[name] = length
        print("Річку додано")
    elif n == "2":
        name = input("Назва річки для видалення: ")
        if name in richky:
            del richky[name]
            print("Річку видалено")
        else:
            print("Такої річки немає")
    elif n == "3":
        for name, length in richky.items():
            print(name, "-", length, "км")
    elif n == "0":
        break
    else:
        print("Неправильний вибір")
