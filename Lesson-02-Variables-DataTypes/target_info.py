# Python for Cybersecurity
# Project 1: Target Information Manager

# step 01: Create variables

target_name = "Kali Linux"
target_ip = "192.168.1.10"
target_port = 443
protocol = "HTTPS"

# step 02: Store Security Information

authorized = True
response_time = 0.5  # in seconds

# step 03: Display Target Information

print("======================================")
print("           Target Information")
print("======================================")

print("Target Name:", target_name)
print("Target IP:", target_ip)
print("Target Port:", target_port)
print("Protocol:", protocol)

print("Authorized:", authorized)
print("Response Time:", response_time, "seconds")

# step 04: Display Data Types
print("======================================")
print("           Data Types")
print("======================================")

print("Data Type of Target Name:", type(target_name))
print("Data Type of Target IP:", type(target_ip))
print("Data Type of Target Port:", type(target_port))
print("Data Type of Protocol:", type(protocol))
print("Data Type of Authorized:", type(authorized))
print("Data Type of Response Time:", type(response_time))

print("======================================")
print("           Program Completed")
print("======================================")

