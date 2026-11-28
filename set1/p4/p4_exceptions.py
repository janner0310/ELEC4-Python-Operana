# Name: JOFIL OPERANA
# Section: IV-BSIT-B
# Activity: P4 - Exception Handling
# Date: November 27, 2026

def display_menu():
    print("\n===== SAFE MENU PROGRAM =====")
    print("1. Divide Two Numbers")
    print("2. Open and Read a File")
    print("3. Exit")

def divide_numbers():
    try:
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))

        result = first_number / second_number

    except ValueError:
        print("\nInvalid input! Please enter numbers only.")

    except ZeroDivisionError:
        print("\nCannot divide by zero.")

    else:
        print(f"\nResult: {result}")

    finally:
        print("Division operation completed.")

def read_file():
    filename = input("Enter the file name: ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

    except FileNotFoundError:
        print("\nError: File not found. Please check the file name.")

    except PermissionError:
        print("\nError: You do not have permission to open this file.")

    else:
        print("\n===== FILE CONTENTS =====")

        if content:
            print(content)
        else:
            print("The file is empty.")

def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            divide_numbers()

        elif choice == "2":
            read_file()

        elif choice == "3":
            print("\nThank you for using Safe Menu Program!")
            break

        else:
            print("\nInvalid menu choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()