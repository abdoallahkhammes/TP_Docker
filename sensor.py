import socket
import time
import random

server_ip = "server"
port = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((server_ip, port))

while True:
    temperature = random.uniform(20, 35)
    humidity = random.uniform(40, 70)

    data = f"Temperature:{temperature:.2f},Humidity:{humidity:.2f}"
    sock.send(data.encode())

    print("Sent:", data)
    time.sleep(2)
