"""
Assignment 1: Basic Python Programs
Program 4: Temperature Conversion

Problem Statement:
Accept a temperature and its scale (C, F or K) and convert it into Celsius.
"""

# Temperature Conversion Programme
def convert_to_celsius(value, from_scale):
    from_scale = from_scale.upper()

    if from_scale == "C":
        return value
    elif from_scale == "F":
        return (value - 32) * 5 / 9
    elif from_scale == "K":
        return value - 273.15
    else:
        raise ValueError("Galat scale. Use C, F, or K.")


value = float(input("Enter temperature: "))
scale = input("Enter scale (C, F, K): ")

result = convert_to_celsius(value, scale)
print(f"Temperature in Celsius: {result:.2f}")
