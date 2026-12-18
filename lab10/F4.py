class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group
        self.grades = []

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"

    def add_grade(self, grade):
        if not isinstance(grade, int) or not 1 <= grade <= 12:
            raise ValueError("Оцінка має бути від 1 до 12.")
        self.grades.append(grade)

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def find_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student
        return None

    def add_student(self, student):
        if self.find_student(student.name):
            return False
        self.students.append(student)
        return True

    def remove_student(self, name):
        student = self.find_student(name)

        if student:
            self.students.remove(student)
            return True
        return False

    def show_students(self):
        print(f"Курс: {self.title}")
        print(self.teacher.info())
        print("Студенти:")

        if not self.students:
            print("Список порожній.")

        for i, student in enumerate(self.students, 1):
            print(f"{i}. {student.info()}")

    def add_grade_to_student(self, name, grade):
        student = self.find_student(name)

        if student:
            student.add_grade(grade)
            return True
        return False

    def show_rating(self):
        print("Рейтинг:")

        rating = sorted(
            self.students,
            key=lambda student: student.average(),
            reverse=True
        )

        if not rating:
            print("Список порожній.")

        for i, student in enumerate(rating, 1):
            print(f"{i}. {student.name} — {student.average():.2f}")


def save_data(course):
    try:
        with open("course_data.txt", "w", encoding="utf-8") as file:
            for student in course.students:
                grades = ",".join(str(g) for g in student.grades)
                file.write(
                    f"{student.name};{student.group};{grades}\n"
                )

        print("Дані збережено.")

    except OSError:
        print("Помилка збереження файла.")


def load_data(course):
    try:
        with open("course_data.txt", "r", encoding="utf-8") as file:
            for i, line in enumerate(file, 1):
                if not line.strip():
                    continue

                try:
                    name, group, grades = line.strip().split(";")

                    if not name.strip() or not group.strip():
                        raise ValueError("Порожнє ім'я або група.")

                    student = Student(name.strip(), group.strip())

                    if grades:
                        for grade in grades.split(","):
                            student.add_grade(int(grade))

                    if not course.add_student(student):
                        raise ValueError("Студент вже існує.")

                except ValueError as error:
                    print(f"Помилка в рядку {i}: {error}")

        print("Дані завантажено.")

    except FileNotFoundError:
        print("Файл відсутній. Створено порожній список.")

    except (OSError, UnicodeError):
        print("Помилка читання файла.")


teacher = Teacher("Olena Kovalenko", "Python")
course = Course("Python", teacher)

load_data(course)

while True:
    print("\n1 — Показати курс")
    print("2 — Додати студента")
    print("3 — Видалити студента")
    print("4 — Знайти студента")
    print("5 — Виставити оцінку")
    print("6 — Показати рейтинг")
    print("7 — Зберегти дані")
    print("0 — Вихід")

    choice = input("Ваш вибір: ")

    if choice == "1":
        course.show_students()

    elif choice == "2":
        name = input("ПІБ: ").strip()
        group = input("Група: ").strip()

        if not name or not group or ";" in name or ";" in group:
            print("Некоректне ім'я або група.")

        elif course.add_student(Student(name, group)):
            print("Студента додано.")

        else:
            print("Такий студент вже існує.")

    elif choice == "3":
        name = input("ПІБ: ").strip()

        if course.remove_student(name):
            print("Студента видалено.")
        else:
            print("Студента не знайдено.")

    elif choice == "4":
        name = input("ПІБ: ").strip()
        student = course.find_student(name)

        if student:
            print(student.info())
            print("Оцінки:", student.grades)
            print(f"Середній бал: {student.average():.2f}")
        else:
            print("Студента не знайдено.")

    elif choice == "5":
        name = input("ПІБ: ").strip()

        try:
            grade = int(input("Оцінка (1–12): "))

            if course.add_grade_to_student(name, grade):
                print("Оцінку додано.")
            else:
                print("Студента не знайдено.")

        except ValueError:
            print("Помилка! Введіть ціле число від 1 до 12.")

    elif choice == "6":
        course.show_rating()

    elif choice == "7":
        save_data(course)

    elif choice == "0":
        print("Роботу програми завершено.")
        break

    else:
        print("Невідомий пункт меню.")
