# Network Port Classification Tool

print("==== NETWORK PORT CLASSIFICATION TOOL ====")

port = int(input("Enter the port number (1-65535): "))

if port < 1 or port > 65535:
    print("\nInvalid port number. Please enter a number between 1 and 65535.")

elif port == 21:
    print("\nPort 21 is used for FTP (File Transfer Protocol).")

elif port == 22:
    print("\nPort 22 is used for SSH (Secure Shell).")

elif port == 23:
    print("\nPort 23 is used for Telnet.")

elif port == 25:
    print("\nPort 25 is used for SMTP (Simple Mail Transfer Protocol).")

elif port == 53:
    print("\nPort 53 is used for DNS (Domain Name System).")

elif port == 80:
    print("\nPort 80 is used for HTTP (Hypertext Transfer Protocol).")

elif port == 443:
    print("\nPort 443 is used for HTTPS (Hypertext Transfer Protocol Secure).")

elif port == 3306:
    print("\nPort 3306 is used for MySQL database.")

elif port == 8080:
    print("\nPort 8080 is used for HTTP alternative (commonly used for web servers).")

else:
    print(f"\nPort {port} is not specifically classified in this tool.")

print("\n==== Program Completed ====")        
