try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Result:", a + b)

    elif choice == 2:
        print("Result:", a - b)

    elif choice == 3:
        print("Result:", a * b)

    elif choice == 4:
        print("Result:", a / b)

    else:
        raise ValueError("Invalid choice")

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError as e:
    print("Error:", e)

finally:
    print("Calculator closed")
