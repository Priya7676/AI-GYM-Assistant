weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))

bmi = weight / (height ** 2)

print("BMI:", round(bmi, 2))
if bmi < 18.5:
    print("High protein diet")

elif bmi < 25:
    print("Balanced diet")

else:
    print("Low calorie diet")