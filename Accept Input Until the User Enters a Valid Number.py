while True:
    try:
        n = int(input("Enter a number: "))

        print("Valid number:", n)
        break

    except ValueError:
        print("Invalid input. Try again")
