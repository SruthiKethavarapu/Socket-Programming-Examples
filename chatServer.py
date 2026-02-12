# server program for chatting between client and server until they press exit

import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("0.0.0.0", 1000))
server.listen(1)
print("Server is waiting for conncetion...")
connection, address = server.accept()
print("Connected to: ", address)
while True:
	clientMessage = connection.recv(1024).decode()
	if clientMessage.lower() == "exit":
		print("Client ended the chat.")
		break
	print("Client: ", clientMessage)

	serverMessage = input("Server: ")
	connection.send(serverMessage.encode())
	if serverMessage.lower() == "exit":
		print("Server ended the chat.")
		break

connection.close()