import socket
import sys

# Create socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Server address
server_address = ("localhost", 1000)

# Connect to server
client.connect(server_address)

# Get message from user
message = input("Enter message: ")
print("Sending:", message)

# Send data
client.sendall(message.encode())

print("ORIGINAL:", message)

# Receive echo from server
data = client.recv(1000).decode()
print("ECHO:", data)

# Close connection
client.close()
