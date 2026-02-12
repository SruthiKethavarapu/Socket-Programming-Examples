# server on different machine program 

import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("0.0.0.0", 1000))
server.listen(1)
print("Server is waiting for client_connection...")
client_connection, client_address = server.accept()
print("Connected to: ", client_address)
data = client_connection.recv(512).decode()
print("Client says: ", data)
client_connection.send("Hello from Sruthi's laptop".encode())
client_connection.close()
server.close()