# Part 1: What is a variable?
target_ip = "192.168.1.10"

# 1.2 How to create variables
name = "Jawad Afridi"
age = 21
port = 443
response_time = 0.5

# 1.3 Display variable values
# We use the print() function to display variables.
print(name)
print(age)
print(port)

# You can also display a label with a variable:
print("Name:", name)
print("Age:", age)
print("Port:", port)
print("Response Time:", response_time)

# 1.4 How to update a variable
# You can change a variable's value whenever required.
print(target_ip)
target_ip = "192.168.1.20"
print(target_ip)

# Part 2: Rules for naming variables
# Good cybersecurity variable names
target_ip = "192.168.1.10"
target_port = 443
service_name = "HTTPS"
scan_status = "Completed"

# Part 3: Understanding Python data types

# 3.1 What is a data type?
# A data type tells Python what kind of value a variable contains.
name = "Jawad Afridi"  # String
age = 21  # Integer
price = 19.99  # Float
authorized = True  # Boolean
list_of_ports = [22, 80, 443]  # List
tuple_of_ips = ("192.168.1.10", "192.168.1.20")  # Tuple
set_of_services = {"SSH", "HTTP", "HTTPS"}  # Set
dictionary_of_info = {"name": "Jawad Afridi", "age": 21, "authorized": True}  # Dictionary

# 3.2 String (str)
# Definition: A string is a data type used to store text and characters.
username = "admin"
ip_address = "192.168.1.10"
protocol = "HTTPS"

print("Username:", username)
print("IP Address:", ip_address)
print("Protocol:", protocol)

# 3.3 Integer (int)
# Definition: Integer stores whole numbers without decimal points.
age = 21
port = 443
response_time = 0

print("Age:", age)
print("Port:", port)
print("Response Time:", response_time)

# 3.4 Float (float)
# Definition: Float stores numbers containing decimal points.
scan_time = 2.5
response_time = 0.45
cpu_usage = 75.5

print("Scan Time:", scan_time)
print("Response Time:", response_time)
print("CPU Usage:", cpu_usage)

# 3.5 Boolean (bool)
# Definition: Boolean stores only two values:
authorized = True
port_open = False

print("Authorized:", authorized)
print("Port Open:", port_open)

# 3.6 List (list)
# Definition: A list stores multiple values in one variable.
ports = [22, 80, 443]
print("Ports:", ports)

print(ports[0])
print(ports[1])
print(ports[2])

# Add a new port
ports.append(8080)
print("Updated Ports:", ports)

# Remove a port
ports.remove(80)
print(ports)


# 3.7 Tuple (tuple)
# Definition: A tuple stores multiple values, but it cannot be modified after creation.
protocol = ("HTTP", "HTTPS", "SSH")
print(protocol)
print(protocol[1])


# 3.8 Dictionary (dict)
# Definition: A dictionary stores information in key-value pairs.
# This is especially useful in cybersecurity.
target = {
    "ip": "192.168.1.10",
    "port": 443,
    "protocol": "HTTPS",
    "status": "open"
}
print("Target Information:", target)
print("Target IP:", target["ip"])
# Update a dictionary value
target["status"] = "closed"
print("Updated Target Information:", target)

# 3.9 Set (set)
# Definition: A set stores unique values. Duplicate values are automatically removed.
ports = {22, 80, 443, 443}
print("Unique Ports:", ports)


# Part 4: How to check data types
# 4.1 The type() function
# Python provides a built-in function called type().
name = "Jawad Afridi"
port = 443
response_time = 0.5
authorized = True

print("Data type of name:", type(name))
print("Data type of port:", type(port))
print("Data type of response_time:", type(response_time))
print("Data type of authorized:", type(authorized))


# Part 5: Type conversion
# 5.1 What is type conversion?
# Type conversion means changing a value from one data type to another.
port = 443  # Integer
print("Data type of port:", type(port))

# Convert integer to string
port = str(port)
print("Data type of port after conversion:", type(port))

print(port)  # Output: "443"

# 5.2 String to integer
port = "443"  # String
print("Data type of port:", type(port))

# Convert string to integer
port = int(port)
print("Data type of port after conversion:", type(port))

print(port)  # Output: 443

# 5.3 Integer to float
port = 443  # Integer
print("Data type of port:", type(port))

# Convert integer to float
port = float(port)
print("Data type of port after conversion:", type(port))

print(port)  # Output: 443.0

# 5.4 Float to integer
port = 443.99  # Float
print("Data type of port:", type(port))

# Convert float to integer
port = int(port)
print("Data type of port after conversion:", type(port))

print(port)  # Output: 443

# 5.5 An important conversion error
# port = "hello"
# port = int(port)
# print(port)  # This will raise a ValueError because "hello" cannot be converted to an integer.

# Part 6: Difference between = and ==
# This is very important for programming.
port = 443  # This is an assignment operator. It assigns the value 443 to the variable port.
print(port == 443)