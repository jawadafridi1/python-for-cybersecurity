# Cybersecurity Access Control Tool

print("==== ACCESS CONTROL TOOL ====")

# User information
username = input("Enter username: ")

authorized_users = input("Are you authorized user? (yes/no): ").lower()
lab_target = input("Is this an approved lab target? (yes/no): ").lower()

# Access Verification
if authorized_users == "yes" and lab_target == "yes":

    print(f"\nAccess granted to {username}. You may continue with the authorized lab.")

elif authorized_users == "no":
    print(f"\nAccess denied to {username}. You are not an authorized user.")

elif lab_target == "no":
    print(f"\nAccess denied to {username}. The target is not an approved lab.")

else:
    print("\nInvalid input. Please answer with 'yes' or 'no'.")


print("\n==== Program Completed ====")