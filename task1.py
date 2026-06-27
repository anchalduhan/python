# Simple Calculator

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b


def clear():
    print("\nCalculator has been cleared.\n")


def calculator():
    print("=" * 40)
    print("      SIMPLE CALCULATOR")
    print("=" * 40)

    while True:
        print("\nChoose an option:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Clear")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "6":
            print("\nThank you for using the calculator!")
            break

        elif choice == "5":
            clear()
            continue

        elif choice in ["1", "2", "3", "4"]:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == "1":
                    result = add(num1, num2)
                    operator = "+"

                elif choice == "2":
                    result = subtract(num1, num2)
                    operator = "-"

                elif choice == "3":
                    result = multiply(num1, num2)
                    operator = "*"

                elif choice == "4":
                    result = divide(num1, num2)
                    operator = "/"

                print(f"\nResult: {num1} {operator} {num2} = {result}")

            except ValueError:
                print("\nInvalid input! Please enter numeric values only.")

        else:
            print("\nInvalid choice! Please select between 1 and 6.")


# Run the calculator
calculator()