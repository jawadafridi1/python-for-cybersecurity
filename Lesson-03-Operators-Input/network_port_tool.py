# Project 2: Network Port Information Tool

print("\n==== Network Port Information Tool ====\n")

# Take user input
id_address = input("Enter the IP address: ")
port = int(input("Enter the port number: "))

# Display network port information
print("\n==== Network Port Information ====")
print(f"IP Address: {id_address}")
print(f"Port Number: {port}")

# Validate port range
if port >= 1 and port <= 65535:
    print("The port number is valid.")

    # identify common ports
    if port == 21:
        print("Service: FTP (File Transfer Protocol)")

    elif port == 22:
        print("Service: SSH (Secure Shell)")

    elif port == 25:
        print("Service: SMTP (Simple Mail Transfer Protocol)")

    elif port == 53:
        print("Service: DNS (Domain Name System)")

    elif port == 80:
        print("Service: HTTP (Hypertext Transfer Protocol)")

    elif port == 443:
        print("Service: HTTPS (Hypertext Transfer Protocol Secure)")
        
    elif port == 3306:
        print("Service: MySQL Database")    

    else:
        print("Invalid port number. Please enter a port number between 1 and 65535.")

print("\n===Thank you for using the Network Port Information Tool!===")

