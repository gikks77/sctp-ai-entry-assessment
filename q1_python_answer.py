def convertTemp(value, unit):
    # Convert Celsius to Fahrenheit.
    if unit == "C":
        return round((value * 9 / 5) + 32, 2)

    # Convert Fahrenheit to Celsius.
    elif unit == "F":
        return round((value - 32) * 5 / 9, 2)

    # Return -1 if the unit is not valid.
    else:
        return -1


# Test the function
print(convertTemp(100, "C"))      # 212.0
print(convertTemp(32, "F"))       # 0.0
print(convertTemp(37, "C"))       # 98.6
print(convertTemp("invalid", "X")) # -1