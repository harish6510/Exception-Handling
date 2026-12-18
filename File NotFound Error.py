try:
    name = input("Enter file name: ")

    with open(name, "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File does not exist")
