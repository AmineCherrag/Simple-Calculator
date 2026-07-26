# Calculator
# A simple command-line calculator built with Python

history = []


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        print("Error: Cannot divide by zero.")
        return None
    return a / b


def power(a, b):
    return a ** b


def square_root(a):
    if a < 0:
        print("Error: Cannot get square root of a negative number.")
        return None
    return a ** 0.5


def get_number(prompt):
    while True:
        user_input = input(prompt)
        try:
            return float(user_input)
        except ValueError:
            print("Please enter a valid number.")


def format_result(number):
    # Show as integer if there's no decimal part (e.g. 4.0 -> 4)
    if number == int(number):
        return int(number)
    return round(number, 4)


def show_menu():
    print("\n=============================")
    print("       IBM CALCULATOR        ")
    print("=============================")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Square Root")
    print("7. View History")
    print("8. Clear History")
    print("9. Exit")
    print("=============================")


def show_history():
    if len(history) == 0:
        print("No calculations yet.")
    else:
        print("\n--- Calculation History ---")
        for item in history:
            print(item)


def run():
    print("Welcome to the IBM Calculator!")

    while True:
        show_menu()
        choice = input("Choose an option (1-9): ")

        # Addition
        if choice == "1":
            a = get_number("Enter the first number: ")
            b = get_number("Enter the second number: ")
            result = add(a, b)
            symbol = "+"
            if result is not None:
                result = format_result(result)
                print(f"Result: {result}")
                history.append(f"{a} {symbol} {b} = {result}")

        # Subtraction
        elif choice == "2":
            a = get_number("Enter the first number: ")
            b = get_number("Enter the second number: ")
            result = subtract(a, b)
            symbol = "-"
            if result is not None:
                result = format_result(result)
                print(f"Result: {result}")
                history.append(f"{a} {symbol} {b} = {result}")

        # Multiplication
        elif choice == "3":
            a = get_number("Enter the first number: ")
            b = get_number("Enter the second number: ")
            result = multiply(a, b)
            symbol = "*"
            if result is not None:
                result = format_result(result)
                print(f"Result: {result}")
                history.append(f"{a} {symbol} {b} = {result}")

        # Division
        elif choice == "4":
            a = get_number("Enter the first number: ")
            b = get_number("Enter the second number: ")
            result = divide(a, b)
            symbol = "/"
            if result is not None:
                result = format_result(result)
                print(f"Result: {result}")
                history.append(f"{a} {symbol} {b} = {result}")

        # Power
        elif choice == "5":
            a = get_number("Enter the first number: ")
            b = get_number("Enter the second number: ")
            result = power(a, b)
            symbol = "^"
            if result is not None:
                result = format_result(result)
                print(f"Result: {result}")
                history.append(f"{a} {symbol} {b} = {result}")

        # Square root (only needs one number)
        elif choice == "6":
            a = get_number("Enter a number: ")
            result = square_root(a)
            if result is not None:
                result = format_result(result)
                print(f"Result: {result}")
                history.append(f"sqrt({a}) = {result}")

        # View history
        elif choice == "7":
            show_history()

        # Clear history
        elif choice == "8":
            history.clear()
            print("History cleared.")

        # Exit
        elif choice == "9":
            print("Goodbye!")
            break

        # Invalid option
        else:
            print("Invalid option. Please choose a number from 1 to 9.")


# This runs the program when you execute the file
if __name__ == "__main__":
    run()
