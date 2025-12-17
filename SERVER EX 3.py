import socket
import sys

# Create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind to address
server_address = ("localhost", 10000)
server.bind(server_address)

# Listen for incoming connections
server.listen(1)
print("Waiting for a connection...")

# Accept a connection
connection, client_address = server.accept()
print("Connection established from:", client_address)

# Receive data
data = connection.recv(1000)
print("Received:", data.decode())

# Send data back (echo)
connection.sendall(data)

# Close connection
connection.close()
server.close()
