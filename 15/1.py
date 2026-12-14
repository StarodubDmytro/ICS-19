import tkinter as tk
import json

workers = []

def add_worker():
    name = entry_name.get()
    count = entry_count.get()

    if name != "" and count != "":
        worker = {
            "Працівник": name, "Кількість лікарняних": int(count)}

        workers.append(worker)
        entry_name.delete(0, tk.END)
        entry_count.delete(0, tk.END)
def save_workers():
    f = open("workers.json", "w", encoding="utf-8")
    json.dump(workers, f, ensure_ascii=False, indent=4)
    f.close()
    box.delete("1.0", tk.END)
    for worker in workers:
        box.insert(tk.END, worker["Працівник"])
        box.insert(tk.END, " - ")
        box.insert(tk.END, str(worker["Кількість лікарняних"]))
        box.insert(tk.END, "\n")

win = tk.Tk()
win.title("Працівники")
win.geometry("300x220")
win.configure(bg="green")

label_name = tk.Label(text="Прізвище працівника:")
entry_name = tk.Entry(width=25)
label_count = tk.Label(text="Кількість лікарняних:")
entry_count = tk.Entry(width=25)
button_add = tk.Button(text="Додати", command=add_worker)
button_save = tk.Button(text="Зберегти", command=save_workers)
box = tk.Text(width=30, height=5)
label_name.pack()
entry_name.pack()
label_count.pack()
entry_count.pack()
button_add.pack()
button_save.pack()
box.pack()
win.mainloop()
