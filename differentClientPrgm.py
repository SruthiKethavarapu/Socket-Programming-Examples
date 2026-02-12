# client on different machine program

import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("10.200.240.182", 1000))
client.send("Hello from client on Sruthi's laptop".encode())
data = client.recv(512).decode()
print("Server says: ", data)
client.close()