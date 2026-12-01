
import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((HOST, PORT))

    print("Connected to laptop server!")
    print("Start chatting. Type 'exit' to stop.")

    while True:
        message = input("\nYou: ")

        if not message.strip():
            print("Please enter a message.")
            continue

        client.sendall(message.encode("utf-8"))

        response = client.recv(1024).decode("utf-8")
        
        if not response:
            print("Server disconnected.")
            break

        print("Laptop:", response)

        if message.lower() == "exit":
            break

except ConnectionRefusedError:
    print("Connection failed: Laptop server is not running.")

except OSError as error:
    print("Network error:", error)

finally:
    client.close()
    print("Connection closed.")
