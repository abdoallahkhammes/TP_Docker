import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("0.0.0.0", 5000))
server.listen(5)

print("Server is running...")

while True:
    client, addr = server.accept()
    while True:
        data = client.recv(1024).decode()
        if not data:
            break
        print("Received:", data)
