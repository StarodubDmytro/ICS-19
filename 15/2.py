import tkinter as tk

def find_divisors():
    number = int(entry_number.get())

    result = ""

    for i in range(1, number + 1):
        if number % i == 0:
            result = result + str(i) + " "

    entry_result.delete(0, tk.END)
    entry_result.insert(0, result)

win = tk.Tk()
win.title("Дільники числа")
win.geometry("300x180")

label_number = tk.Label(text="Введіть число:")
entry_number = tk.Entry()

button = tk.Button(text="Знайти дільники", command=find_divisors)

label_result = tk.Label(text="Дільники числа:")
entry_result = tk.Entry()

label_number.pack()
entry_number.pack()

button.pack()

label_result.pack()
entry_result.pack()

win.mainloop()
