arr = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter index: "))
    print("Element:", arr[index])

except IndexError:
    print("Index is out of range")
