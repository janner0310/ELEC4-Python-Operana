# Name: JOFIL OPERANA
# Section: IV-BSIT-B
# Activity: P7 - Student Management System with Classes
# Date: December 5, 2026


class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = grade  # Private attribute

    #Displays the student's information.
    def display_info(self):
        print("-------------------------")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("Grade:", self.__grade)

    # Returns the private grade.
    def get_grade(self):
        return self.__grade

    #Updates the grade only if it is valid.
    def set_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully!")
        else:
            print("Invalid grade. Grade must be between 0 and 100.")

    #Updates the student's other information.
    def update_info(self, name, course):
        self.name = name
        self.course = course
        print("Student information updated successfully!")


class Subject:
    def __init__(self, subject_code, subject_name, units):
        self.subject_code = subject_code
        self.subject_name = subject_name
        self.units = units

    def display_subject(self):
        print("Subject Code:", self.subject_code)
        print("Subject Name:", self.subject_name)
        print("Units:", self.units)


class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_section(self):
        print("\n===== SECTION INFORMATION =====")
        print("Section:", self.section_name)

        print("\nAssigned Subject:")
        self.subject.display_subject()

        print("\n===== STUDENT LIST =====")

        for student in self.students:
            student.display_info()


def main():
    #Create a subject object.
    programming = Subject("ELEC4", "Python Programming", 3)

    #Create a section object.
    section = Section("IV-BSIT-B", programming)

    #Create three student objects.
    student1 = Student("2026001", "Juan Dela Cruz", "BSIT", 89.50)
    student2 = Student("2026002", "janner operana", "BSIT", 92.00)
    student3 = Student("2026003", "Pepito Manaloto", "BSIT", 85.00)

    #Add students to the section.
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    #Update the first student's information.
    print("\n===== UPDATING STUDENT =====")
    student1.update_info("Jofil Operana", "BSIT-IV-B")
    student1.set_grade(95.00)

    #Try an invalid grade to demonstrate validation.
    student2.set_grade(150)

    #Display the section and all students.
    section.display_section()


if __name__ == "__main__":
    main()
