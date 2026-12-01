
import socket

HOST = "0.0.0.0"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen(1)

print("Server is running...")
print("Waiting for Android client...")

client_socket, client_address = server.accept()

print("Android connected:", client_address)
print("Start chatting! Type 'exit' to stop.")

with client_socket:
    while True:
        data = client_socket.recv(1024)

        if not data:
            print("Client disconnected.")
            break

        message = data.decode("utf-8")
        print("\nAndroid:", message)

        if message.lower() == "exit":
            client_socket.send("Goodbye!".encode("utf-8"))
            break

        reply = input("Laptop reply: ")
        client_socket.send(reply.encode("utf-8"))

server.close()
print("Server closed.")
