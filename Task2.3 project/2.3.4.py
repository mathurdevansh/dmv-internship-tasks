#Calculate Factorial Using Functions
'''Requirements

   Accept a number
   Create a factorial function
   Return and display the result

Sample Output

    Enter Number: 5
    Factorial: 120'''
def factorial(n):
    if n < 0:
        return "Error: Factorial is not defined for negative numbers"
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
try:
    num = int(input("Enter Number: "))
    print("Factorial:", factorial(num))
except ValueError as e:
    print("Error:", e)
    