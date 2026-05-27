'''Return Values from Functions

Concepts Covered

   return statement
   Function outputs

Example

    def add(a, b):
        return a + b
    
    result = add(10, 20)
    print(result)
    '''
import math

def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero"
while True:
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    try:
        choice = input("Enter choice (1-4): ")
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
        else:
            print("Invalid input")
    except ValueError as e:
        print("Error:", e)



