# Implement Nested Loop
# Check eligibility for college admission based on marks and age
marks = int(input("Enter your marks: "))
age = int(input("Enter your age: "))

if marks >= 60:
    if age >= 18:
        print("You are eligible for college admission")
    else:
        print("You are not eligible for college admission due to age")
else:
    print("You are not eligible for college admission due to marks")

#ATM withdrawal validation
balance = float(input("Enter your account balance: "))
withdrawal_amount = float(input("Enter withdrawal amount: "))
if withdrawal_amount <= balance:
    if withdrawal_amount <= 1000:
        print("Withdrawal successful")
    else:
        print("Withdrawal amount exceeds the limit of $1000")
else:
    print("Insufficient balance")

#   Determine employee bonus eligibility
years = int(input("Enter years of service: "))
performance = input("Enter performance rating (excellent, good, average): ")
if years >= 5:
    if performance == "excellent":
        print("You are eligible for a bonus of $1000")
    elif performance == "good":
        print("You are eligible for a bonus of $500")
    else:
        print("You are not eligible for a bonus due to average performance")
else:    print("You are not eligible for a bonus due to insufficient years of service")
