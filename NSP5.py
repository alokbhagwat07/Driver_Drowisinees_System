#This program scans the open ports of a system, similar to how mobile security apps check network vulnerabilities. 
 
# This program scans the open ports of a system

'''import socket

target = input("Enter target IP address: ")

print("\nScanning target:", target)
print("Please wait...\n")

# Increased range so we can detect port 5000
for port in range(1, 6001):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target, port))

    if result == 0:
        print("Port", port, "is OPEN")

    s.close()

print("\nScanning Completed!")'''


import socket
target=input("Enter target ip address:")

print("\nScanning Target:", target)
print("Please Wait....\n")

for port in range(1,6001):
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(0.5)

    result=s.connect_ex((target,port))

    if result==0:
        print("Port",port,"is open")

        s.close()
print("\nScanning Completed")