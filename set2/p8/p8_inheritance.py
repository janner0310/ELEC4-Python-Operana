
# Name: JOFIL OPERANA
# Section: IV-BSIT-B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 6, 2026


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hello! My name is", self.name)
        print("I am", self.age, "years old.")


# Child class: Student
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Overrides the parent introduce() method.
    def introduce(self):
        print("\n===== STUDENT INTRODUCTION =====")
        print("Hello! My name is", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Course:", self.course)


# Child class: Teacher
class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    # Overrides the parent introduce() method.
    def introduce(self):
        print("\n===== TEACHER INTRODUCTION =====")
        print("Hello! My name is", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.employee_id)
        print("Subject:", self.subject)


# Main program
def main():
    # Create objects from different classes.
    person1 = Person("Jofil", 21)
    student1 = Student("Pepito Manaloto", 21, "2026001", "BSIT")
    teacher1 = Teacher("Maria Osawa", 35, "T1001", "Python Programming")

    # Store different objects in one list.
    people = [person1, student1, teacher1]

    # Demonstrate polymorphism.
    print("===== PEOPLE INTRODUCTION =====")

    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Explanation:
# Inheritance allows Student and Teacher to reuse the attributes
# and methods of the Person parent class.
# The super() function initializes the common name and age attributes.
# Polymorphism is demonstrated when different objects use the same
# introduce() method but produce different outputs.
