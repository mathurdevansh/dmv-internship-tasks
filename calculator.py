import math

def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero")
    return x / y
def sine(x):
    return math.sin(x)
def cosine(x):
    return math.cos(x)
def tangent(x):
    return math.tan(x)
def degrees_to_radians(degrees):
    return degrees * (math.pi / 180)
def radians_to_degrees(radians):
    return radians * (180 / math.pi)
def square_root(x):
    if x < 0:
        raise ValueError("Cannot take square root of a negative number")
    return math.sqrt(x)
def logarithm(x, base=math.e):
    if x <= 0:
        raise ValueError("Logarithm undefined for non-positive values")
    return math.log(x, base)

while True:
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Sine")
    print("6. Cosine")
    print("7. Tangent")
    print("8. Degrees to Radians")
    print("9. Radians to Degrees")
    print("10. Square Root")
    print("11. Logarithm")
    print("12. Exit")
    choice = input("Enter choice (1-12): ")

    try:
        if choice == '1':
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Result:", add(num1, num2))
        elif choice == '2':
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Result:", subtract(num1, num2))
        elif choice == '3':
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Result:", multiply(num1, num2))
        elif choice == '4':
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Result:", divide(num1, num2))
        elif choice == '5':
            angle = float(input("Enter angle in radians: "))
            print("Result:", sine(angle))
        elif choice == '6':
            angle = float(input("Enter angle in radians: "))
            print("Result:", cosine(angle))
        elif choice == '7':
            angle = float(input("Enter angle in radians: "))
            print("Result:", tangent(angle))
        elif choice == '8':
            degrees = float(input("Enter degrees: "))
            print("Result:", degrees_to_radians(degrees))
        elif choice == '9':
            radians = float(input("Enter radians: "))
            print("Result:", radians_to_degrees(radians))
        elif choice == '10':
            num = float(input("Enter number: "))
            print("Result:", square_root(num))
        elif choice == '11':
            num = float(input("Enter number: "))
            base = input("Enter base (default is e): ")
            if base:
                base = float(base)
                print("Result:", logarithm(num, base))
            else:
                print("Result:", logarithm(num))
        elif choice == '12':
            break
        else:
            print("Invalid input")
    except ValueError as e:
        print("Error:", e)