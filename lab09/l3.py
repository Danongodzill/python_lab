class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print(f"Оцінка {grade} не додається.")

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}, середній = {self.average():.2f}"


s1 = Student("Anna")
for g in [11, 11, 10]:
    s1.add_grade(g)

s2 = Student("Ivan")
for g in [9, 10, 9.5]:
    s2.add_grade(g)

s3 = Student("Olha")
for g in [11, 11, 12]:
    s3.add_grade(g)

s4 = Student("Max")
for g in [8, 9, 8]:
    s4.add_grade(g)

s5 = Student("Sofia")
for g in [12, 11, 11]:
    s5.add_grade(g)

students = [s1, s2, s3, s4, s5]

for st in students:
    print(f"{st.name} - {st.average():.2f}")

max_avg = max(st.average() for st in students)
best_students = [st for st in students if abs(st.average() - max_avg) < 1e-9]

for best in best_students:
    print(f"Найкращий результат: {best.name} - {best.average():.2f}")
