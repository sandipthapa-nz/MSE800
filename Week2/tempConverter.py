def extractValuesOnly(mixTemp):
    return float(mixTemp[1:])

def convertTemp(temperature):
    if temperature.startswith("C"):
        celsius = extractValuesOnly(temperature)
        fahrenheit = (celsius * 9.0/5.0) + 32.0
        return f"F{fahrenheit:.2f}"
    elif temperature.startswith("F"):
        fahrenheit = extractValuesOnly(temperature)
        celsius = (fahrenheit - 32.0) * 5.0/9.0
        return f"C{celsius:.2f}"
    else:
        return "Invalid input.Please enter the temperature with the correct 'C' or 'F' prefix."

user_input = input("Enter the temperature starting with 'C' or 'F': ")
result = convertTemp(user_input)
print(f"{user_input} converts to {result}")