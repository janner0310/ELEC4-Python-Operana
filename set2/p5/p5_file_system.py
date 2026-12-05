# Name: JOFIL OPERANA
# Section: IV-BSIT-B
# Activity: P5 - Student Information File System
# Date: December 4, 2026

import os

FILE_NAME = os.path.join(os.path.dirname(__file__), "students.txt")


def load_students():
    students = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    student = {
                        "id": data[0],
                        "name": data[1],
                        "course": data[2],
                        "average": float(data[3])
                    }
                    students.append(student)

    except FileNotFoundError:
        print("No existing records found. Starting with an empty list.")

    return students


def save_students(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            line = (
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )
            file.write(line)


def add_student(students):
    print("\n--- ADD STUDENT ---")

    student_id = input("Enter student ID: ").strip()

    if any(student["id"] == student_id for student in students):
        print("Error: Student ID already exists.")
        return

    name = input("Enter full name: ").strip()
    course = input("Enter course/section: ").strip()

    try:
        average = float(input("Enter general average: "))

        if not 0 <= average <= 100:
            print("Error: Average must be between 0 and 100.")
            return

    except ValueError:
        print("Error: Please enter a valid number for the average.")
        return

    if not student_id or not name or not course:
        print("Error: All fields are required.")
        return

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    }

    students.append(student)
    save_students(students)

    print("\nStudent added and saved successfully!")


def display_students(students):
    print("\n--- ALL STUDENTS ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("-------------------------")
        print("Student ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", f"{student['average']:.2f}")

    print("-------------------------")
    print("Total students:", len(students))


def search_student(students):
    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter student ID to search: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent found!")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", f"{student['average']:.2f}")
            return

    print("Error: Student not found.")


def update_student(students):
    print("\n--- UPDATE STUDENT ---")

    student_id = input("Enter student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("Student found. Enter the new information.")

            name = input("Enter new full name: ").strip()
            course = input("Enter new course/section: ").strip()

            try:
                average = float(input("Enter new general average: "))

                if not 0 <= average <= 100:
                    print("Error: Average must be between 0 and 100.")
                    return

            except ValueError:
                print("Error: Please enter a valid number.")
                return

            if not name or not course:
                print("Error: All fields are required.")
                return

            student["name"] = name
            student["course"] = course
            student["average"] = average

            save_students(students)
            print("Student information updated successfully!")
            return

    print("Error: Student not found.")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Thank you for using the Student Information System!")
            break
        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
