# server program for chatting between client and server until they press exit

import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("10.200.240.182", 1000))
while True:
	message = input("Clinet: ")
	client.send(message.encode())
	if message.lower() == "exit":
		print("Client ended the chat.")
		break

	serverMessage = client.recv(1024).decode()
	if serverMessage.lower() == "exit":
		print("Server ended the chat.")
		break

	print("Server: ",serverMessage)
client.close()