
import socket
import hashlib
from pathlib import Path

HOST = "0.0.0.0"
PORT = 5001

SAVE_DIR = Path(__file__).resolve().parent.parent / "received_files"
SAVE_DIR.mkdir(parents=True, exist_ok=True)


def receive_exact(sock, size):
    data = bytearray()

    while len(data) < size:
        chunk = sock.recv(size - len(data))
        if not chunk:
            raise ConnectionError("Connection interrupted")
        data.extend(chunk)

    return bytes(data)


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    server.bind((HOST, PORT))
    server.listen(1)

    print("SHA-256 File Receiving Server")
    print("Waiting for Android file...")

    conn, address = server.accept()

    with conn:
        print("Android connected:", address)

        name_length = int.from_bytes(receive_exact(conn, 2), "big")
        if not 1 <= name_length <= 255:
            raise ValueError("Invalid filename length")

        filename = receive_exact(conn, name_length).decode("utf-8")
        filename = Path(filename).name

        file_size = int.from_bytes(receive_exact(conn, 8), "big")
        expected_hash = receive_exact(conn, 32)

        destination = SAVE_DIR / filename
        temp_file = SAVE_DIR / (filename + ".part")

        print("Receiving:", filename)
        print("File size:", file_size, "bytes")

        file_hash = hashlib.sha256()
        remaining = file_size

        try:
            with open(temp_file, "wb") as file:
                while remaining > 0:
                    chunk = conn.recv(min(4096, remaining))
                    if not chunk:
                        raise ConnectionError("File transfer interrupted")

                    file.write(chunk)
                    file_hash.update(chunk)
                    remaining -= len(chunk)

            actual_hash = file_hash.digest()

            if actual_hash != expected_hash:
                conn.sendall(b"HASH_MISMATCH")
                raise ValueError("SHA-256 verification failed")

            final_destination = destination
            counter = 1

            while final_destination.exists():
                final_destination = SAVE_DIR / (
                    f"{destination.stem}_{counter}{destination.suffix}"
                )
                counter += 1

            temp_file.replace(final_destination)
            conn.sendall(b"FILE_RECEIVED")

            print("SHA-256 verification: PASSED")
            print("File received successfully!")
            print("Saved at:", final_destination)

        except Exception:
            if temp_file.exists():
                temp_file.unlink()
            raise

except Exception as error:
    print("Transfer error:", error)

finally:
    server.close()
    print("File server closed.")
