
import socket

PORT = 5000

LAPTOP_IP = input("Enter laptop IP address: ").strip()

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((LAPTOP_IP, PORT))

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
