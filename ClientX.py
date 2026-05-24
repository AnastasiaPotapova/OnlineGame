import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 8001))

while True:
    msg = client.recv(1024).decode()
    print(msg)
    if msg == "Your turn":
        move = input("Введите ячейку (0-8) ")
        client.send(move.encode())
