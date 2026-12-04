# Login Authentication System

print("==== Login Authentication System ====")

# Stored demo credentials

correct_username = "jawad"
correct_password = "afridi"

# User input for username and password

username = input("Enter username: ")
password = input("Enter password: ")

# Authentication
if username == correct_username:
    if password == correct_password:
        print("\nLogin Successful !")
        print("Welcome to the System.")

    else:
        print("\nIncorrect password.")

else:
    print("\nUsername not found.")

print("\n====Program Completed==== ") 

