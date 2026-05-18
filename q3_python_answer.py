def formatName(firstName, lastName):
    # Return the name as: LastName, FirstName
    return lastName.capitalize() + ", " + firstName.capitalize()


def formatInitials(firstName, lastName):
    # Take the first letter from each name and make it uppercase.
    return firstName[0].upper() + "." + lastName[0].upper() + "."


# Test the functions
print(formatName("Alice", "Tan"))      # Tan, Alice
print(formatName("bob", "lim"))        # Lim, Bob
print(formatInitials("Alice", "Tan"))  # A.T.
print(formatInitials("bob", "lim"))    # B.L.