# Name: JOFIL OPERANA
# Section: IV-BSIT-B
# Activity: P6 - Recursion Toolkit
# Date: December 5, 2026

# Base case: If n is 0 or 1, return 1.
# Recursive call: Multiply n by the factorial of n - 1.
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: If n is 0, return 0; if n is 1, return 1.
# Recursive call: Add the two previous Fibonacci numbers.
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


    # Base case: If n is 0, return 0.
# Recursive call: Add n to the sum of numbers from 1 to n - 1.
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: If the list is empty, return False.
# Recursive call: Check the first item, then search the remaining list.
def search(items, target):
    if len(items) == 0:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        try:
            if choice == "1":
                n = int(input("Enter a non-negative number: "))

                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Factorial:", factorial(n))

            elif choice == "2":
                n = int(input("Enter the Fibonacci index: "))

                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Fibonacci number:", fibonacci(n))
                    print("First", n, "terms:")

                    for i in range(n):
                        print(fibonacci(i), end=" ")

                    print()

            elif choice == "3":
                n = int(input("Enter a positive number: "))

                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Sum:", sum_numbers(n))

            elif choice == "4":
                items = input("Enter numbers separated by commas: ")
                numbers = [int(item.strip()) for item in items.split(",")]

                target = int(input("Enter the number to search: "))

                print("Found:", search(numbers, target))

            elif choice == "5":
                print("Thank you for using the Recursion Toolkit!")
                break

            else:
                print("Invalid choice. Please select 1-5.")

        except ValueError:
            print("Invalid input. Please enter numbers only.")


if __name__ == "__main__":
    main()