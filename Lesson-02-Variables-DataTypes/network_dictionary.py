# Project 3: Network Information Dictionary

network_info = {
    "device_name": "Windows Server",
    "ip_address": "192.168.1.100",
    "port": 3389,
    "protocol": "RDP",
    "status": "active",
    "authorized": True,
    "response_time": 0.2  # in seconds
}

print("======================================")
print("        Network Information")
print("======================================")

print("Device Name:", network_info["device_name"])
print("IP Address:", network_info["ip_address"])
print("Port:", network_info["port"])
print("Protocol:", network_info["protocol"])
print("Status:", network_info["status"])
print("Authorized:", network_info["authorized"])
print("Response Time:", network_info["response_time"], "seconds")

print("======================================")
