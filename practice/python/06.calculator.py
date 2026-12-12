def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

def main():
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    print("Simple Python Calculator (type 'q' to quit)")

    while True:
        choice = input("\nChoose operation (+, -, *, /) or 'q': ").strip()
        if choice.lower() == "q":
            print("Goodbye!")
            break

        if choice not in operations:
            print("Invalid operator. Please choose +, -, *, or /.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        result = operations[choice](num1, num2)
        print(f"Result: {num1} {choice} {num2} = {result}")

main()

