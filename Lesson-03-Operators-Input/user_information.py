# Practical Project 1: User Information Tool

print("\n==== User Information Tool ====\n")

# Take user input

name = input("Enter your name: ")
age = int(input("Enter your age: "))
country = input("Enter your country: ")

# Display user information
print("\n==== User Information ====")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Country: {country}")

# check eligibility based on age
print("\n==== Eligibility Check ====\n")
if age >= 18:
    print("You are eligible for the program.")
else:
    print("You are not eligible for the program. You must be at least 18 years old.")

print("\nThank you for using the User Information Tool!")

print("\n==== Program completed successfully. ====\n")
