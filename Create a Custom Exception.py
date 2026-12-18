class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter age: "))

    if age < 0:
        raise InvalidAgeError("Age cannot be negative")

    elif age < 18:
        raise InvalidAgeError("You are not eligible to vote")

    print("You are eligible to vote")

except InvalidAgeError as e:
    print(e)

except ValueError:
    print("Enter a valid age")
