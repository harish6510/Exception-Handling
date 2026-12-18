try:
    n = int(input("Enter a number: "))
    print("Number:", n)

except ValueError:
    print("Invalid number")

finally:
    print("Program execution completed")
