def calculatebmi(height, weight):
    interpretation = ""
    bmi = weight / (height ** 2)

    # conditions to check BMI interpretation
    if bmi < 18.5:
        interpretation = "Underweight"
    elif 18.5 <= bmi < 24.9:
        interpretation = "Normal weight"
    elif 25 <= bmi < 29.9:
        interpretation = "Overweight"
    else:
        interpretation = "Obesity"
    return bmi, interpretation

# get user input
height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kilograms: "))

# get returned values from the function
bmi, interpretation = calculatebmi(height, weight)

print(f"Your BMI score is: {bmi:.2f} which is considered {interpretation}.")
