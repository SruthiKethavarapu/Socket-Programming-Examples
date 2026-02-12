# sample client program

import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 1000))
client.send("Hello from client".encode())
data = client.recv(512).decode()
print("Server says: ", data)
client.close()