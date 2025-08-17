def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    return x / y if y != 0 else "Cannot divide by zero"

def modulus(x, y):
    return x % y

def power(x, y):
    return x ** y

def log_operation(operation, result):
    with open("history.txt", "a") as file:
        file.write(f"{operation} = {result}\n")

def view_history():
    try:
        with open("history.txt", "r") as file:
            print("\nCalculation History:")
            print(file.read())
    except FileNotFoundError:
        print("No history found.")

def calculator():
    while True:
        print("\n--- Python CLI Calculator ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Power")
        print("7. View History")
        print("8. Exit")

        choice = input("Choose operation (1-8): ")

        if choice == '8':
            print("Goodbye!")
            break
        elif choice == '7':
            view_history()
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numbers.")
            continue

        if choice == '1':
            result = add(num1, num2)
            operation = "{num1} + {num2}"
        elif choice == '2':
            result = subtract(num1, num2)
            operation = f"{num1} - {num2}"
        elif choice == '3':
            result = multiply(num1, num2)
            operation = f"{num1} * {num2}"
        elif choice == '4':
            result = divide(num1, num2)
            operation = f"{num1} / {num2}"
        elif choice == '5':
            result = modulus(num1, num2)
            operation = f"{num1} % {num2}"
        elif choice == '6':
            result = power(num1, num2)
            operation = f"{num1} ^ {num2}"
        else:
            print("Invalid choice.")
            continue

        print(f"Result: {result}")
        log_operation(operation, result)

calculator()
