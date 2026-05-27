# Handle Multiple Conditions
# use and or not

#   Login validation
username = input("Enter username: ")
password = input("Enter password: ")
if username == "admin" and password == "password123":
    print("Login successful")
else:    print("Invalid username or password")

#   Loan eligibility checker
age = int(input("Enter your age: "))
income = float(input("Enter your annual income: "))
if age >= 18 and income >= 30000:
    print("You are eligible for a loan")
else:
    print("You are not eligible for a loan")

#Scholarship eligibility system
gpa = float(input("Enter your GPA: "))
extracurricular = input("Do you participate in extracurricular activities? (yes/no): ")
if gpa >= 7.5 and extracurricular.lower() == "yes":
    print("You are eligible for a scholarship")
else:    print("You are not eligible for a scholarship")
