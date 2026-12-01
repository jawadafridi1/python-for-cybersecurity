# Lesson 3: Operators and Input

# What is Operators?
# Operators are symbols that perform operations on variables and values.
a = 10
b = 5

result = a + b  # Addition
print("Addition:", result)

# types of operators
# 1. Arithmetic Operators
number = 15
result = number % 2  # Modulus operator returns the remainder of a division
print("\n\nModulus:", result)

# Pratical 1: Arthmetic Operators
x = 20
y = 4

print("\n\nAddition:", x + y)        # Addition
print("Subtraction:", x - y)     # Subtraction
print("Multiplication:", x * y)  # Multiplication
print("Division:", x / y)        # Division
print("Modulus:", x % y)          # Modulus
print("Exponentiation:", x ** y)  # Exponentiation
print("Floor Division:", x // y)  # Floor Division
print("Greater than:", x > y)    # Greater than
print("Less than:", x < y)       # Less than

# Assignment Operators
# Assignment operators are used to assign values to variables.
port = 80
print("\n\nInitial port:", port)

port += 10  # Increment port by 10
print("After incrementing by 10:", port)

port -= 5   # Decrement port by 5
print("After decrementing by 5:", port)

port *= 2   # Multiply port by 2
print("After multiplying by 2:", port)

# Comparison Operators
# Comparison operators are used to compare two values.

x = 10
y = 20
print("\n\nIs x equal to y?", x == y)  # Equal to
print("Is x not equal to y?", x != y)  # Not equal to
print("Is x greater than y?", x > y)   # Greater than
print("Is x less than y?", x < y)      # Less than
print("Is x greater than or equal to y?", x >= y)  # Greater than or equal to
print("Is x less than or equal to y?", x <= y)  # Less than or equal to


# Logical Operators
# Logical operators are used to combine conditional statements.
print("\n\nLogical Operators:")

# Logical AND
age = 22
if age > 18 and age < 30:
    print("You are eligible for the program. ")

# Logical OR
if age > 18 or age < 30:
    print("You are not eligible for the program. ")

# Logical NOT
if not (age < 18):
    print("You are not a minor. ")


# Membership Operators
# Membership operators are used to test if a sequence is presented in an object.

ports = [80, 443, 8080]

print("\n\nMembership Operators:")
# Membership operator 'in'
print("Is port 80 in the list?", 80 in ports)  # True
print("Is port 22 in the list?", 22 in ports)  # False

# Membership operator 'not in'
print("Is port 22 not in the list?", 22 not in ports)  # True
print("Is port 443 not in the list?", 443 not in ports)  # False

# Identity Operators
# Identity operators are used to compare the memory locations of two objects.

# Identity operator 'is'
a = [1, 2, 3]
b = a  # b is assigned the same reference as a
c = [1, 2, 3]  # c is a new list with the same values as a

print("\n\nIdentity Operators:")
print("Does a is b?", a is b)  # True, because b references the same object as a
print("Does a is c?", a is c)  # False, because c is a new object
print("a == c:", a == c)  # True, because the values are the same   

# Identity operator 'is not'
print("Does a is not c?", a is not c)  # True, because c is a new object


# User Input in Python
# The input() function allows user input. It takes input from the user and returns it as
name = input("\n\nEnter your name: ")
print("Hello, " + name + "!")

# input() returns a string, so if you want to take numerical input, you need to convert it to the appropriate type.
age =  input("Enter your age: ")
print("You are " + age + " years old.")

# converting input to integer
age = int(input("Enter your age: "))
print(type(age))  # <class 'int'>

#other types of input conversion
height = float(input("Enter your height in meters: "))
print("Your height is " + str(height) + " meters.")

name = str(input("Enter your name: "))
print("Hello, " + name + "!")


# Using f-strings for formatted output
# f-strings provide a way to embed expressions inside string literals, using curly braces {}.
name = "Jawad Afridi"
age = 21

print(f"\n\nMy name is {name} and I am {age} years old.")
