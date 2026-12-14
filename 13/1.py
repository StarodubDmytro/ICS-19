class STUDENT:
    def __init__(self, surname, name, year, course, marks):
        self.surname = surname
        self.name = name
        self.year = year
        self.course = course
        self.marks = marks

    def __del__(self):
        pass

    def change_marks(self, marks):
        self.marks = marks

    def change_surname(self, surname):
        self.surname = surname

    def average(self):
        return sum(self.marks) / len(self.marks)

    def show(self):
        print("Прізвище:", self.surname)
        print("Ім'я:", self.name)
        print("Рік народження:", self.year)
        print("Курс:", self.course)
        print("Оцінки:", self.marks)
        print("Середня оцінка:", self.average())
        print("    ")

students = []
students.append(STUDENT("Стулець", "Іван", 2005, 2, [12, 11, 10]))
students.append(STUDENT("Жук", "Андрій", 2006, 1, [12, 11, 10]))
students.append(STUDENT("Коромисло", "Олег", 2004, 3, [7, 8, 9]))
students.append(STUDENT("Васько", "Максим", 2005, 2, [6, 7, 8]))

students[0].change_surname("Галушка")

for i in range(len(students)):
    for j in range(i + 1, len(students)):
        if students[i].average() < students[j].average():
            temp = students[i]
            students[i] = students[j]
            students[j] = temp
print("Студенти за успішністю:")

for student in students:
    student.show()
