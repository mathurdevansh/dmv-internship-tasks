# use elif statements
#  Student grade classification
marks = int(input("Enter your marks: "))
if marks >= 90:
    print("Grade: A+")
elif marks >= 75:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: F")

#Traffic signal simulation
signal = input("Enter traffic signal color (red, yellow, green): ")
if signal == "red":
    print("Stop")
elif signal == "yellow":
    print("Ready")
elif signal == "green":
    print("Go")
else:
    print("Invalid traffic signal color")


# Weather recommendation system
weather = input("Enter weather condition (sunny, rainy, snowy): ")
if weather == "sunny":
    print("It's a great day for outdoor activities!")
elif weather == "rainy":
    print("Don't forget to take an umbrella!")  
elif weather == "snowy":
    print("Stay warm and drive safely!")    
else:
    print("Invalid weather condition")



