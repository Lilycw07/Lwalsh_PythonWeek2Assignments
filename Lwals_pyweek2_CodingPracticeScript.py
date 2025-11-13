# --- Age Category Checker ---

print("Age Category Checker")

# Ask the user for their age
age_input = input("Enter your age: ")

# Show the data type before conversion
print("Before conversion, the type is:", type(age_input))

# Convert the input to an integer
age = int(age_input)

# Show the data type after conversion
print("After conversion, the type is:", type(age))

# Determine the age category
if age < 13:
    print("You are a child.")
elif age < 18:
    print("You are a teenager.")
else:
    print("You are an adult.")