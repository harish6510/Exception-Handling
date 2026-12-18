d = {"name": "Harish", "course": "CSE"}

try:
    key = input("Enter key: ")
    print("Value:", d[key])

except KeyError:
    print("Key not found in dictionary")
