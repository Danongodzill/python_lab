class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"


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

    def add_student(self, student):
        for item in self.students:
            if item.name.lower() == student.name.lower():
                print("Такий студент вже існує.")
                return False

        self.students.append(student)
        return True

    def remove_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                return True

        return False

    def show_students(self):
        print(f"Курс: {self.title}")
        print(self.teacher.info())
        print("Студенти:")

        for i, student in enumerate(self.students, 1):
            print(f"{i}. {student.info()}")


teacher = Teacher("Olena Kovalenko", "Python")
course = Course("Python", teacher)

course.add_student(Student("Anna Ivanenko", "IT-10"))
course.add_student(Student("Ivan Komarov", "IT-10"))
course.add_student(Student("Olha Petrenko", "IT-11"))
course.add_student(Student("Max Bondarenko", "IT-11"))

course.remove_student("Ivan Komarov")

course.show_students()
