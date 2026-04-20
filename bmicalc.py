print ("=== BMI Calculator ===")
weight = float (input ("Enter weight (kg): "))
height = float (input ("Enter height (m): "))

bmi = weight  / (height ** 2)
print (f"Your BMI is: {round(bmi, 1)}")

if bmi < 18.5:
    print ("Category: Underweight")
elif bmi < 25:
    print ("Category: Normal")
else:
    print ("Category: Overweight")