import socket

server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind(("127.0.0.1", 8000))
server.listen(5)

print("Server running on port 8000")

while True:
    connection, address = server.accept()
    connection.close()