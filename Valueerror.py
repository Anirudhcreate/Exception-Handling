try:
    n=int(input("Enter a number: "))
    print(n)
except ValueError as ex:
    print("Value Error: " , ex)

print("I am outside the try/except block.")
