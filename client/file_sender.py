
import socket
import os
import hashlib

PORT = 5002

print("LAPTOP FILE SENDER - SHA-256")
print("----------------------------")

ANDROID_IP = input("Enter Android phone IP address: ").strip()

file_path = input("Enter the full file path: ").strip().strip('"')

if not os.path.isfile(file_path):
    print("Error: File not found!")
    exit()

filename = os.path.basename(file_path)
file_size = os.path.getsize(file_path)

try:
    file_hash = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            file_hash.update(chunk)

    expected_hash = file_hash.digest()

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(30)
    client.connect((ANDROID_IP, PORT))

    print("Connected to Android receiver!")

    name_bytes = filename.encode("utf-8")
    client.sendall(len(name_bytes).to_bytes(2, "big"))
    client.sendall(name_bytes)
    client.sendall(file_size.to_bytes(8, "big"))
    client.sendall(expected_hash)

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            client.sendall(chunk)

    response = client.recv(1024).decode("utf-8")

    if response == "FILE_RECEIVED":
        print("File sent successfully!")
        print("SHA-256 verification: PASSED")
    else:
        print("Verification failed:", response)

except Exception as error:
    print("Transfer failed:", error)

finally:
    if "client" in locals():
        client.close()
