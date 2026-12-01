# LAN Communication and File Sharing System

A Python-based LAN application that enables real-time text communication and bidirectional file sharing between a Windows laptop and an Android smartphone over the same Wi-Fi network.

## Project Overview

This project demonstrates practical implementation of computer networking concepts using Python TCP socket programming. It establishes communication between two devices connected to a Local Area Network (LAN).

The application supports interactive text messaging, file transfers in both directions, and SHA-256 checksum verification to verify file integrity.

## Key Features

- **Two-way text messaging:** Interactive communication between an Android phone and a Windows laptop.
- **Bidirectional file sharing:** Transfer files from Android to laptop and laptop to Android.
- **SHA-256 integrity verification:** Verify received file contents against the sender's checksum.
- **Multiple file formats:** Tested with image and PDF files.
- **Connection error handling:** Reports connection failures when the receiver is unavailable.
- **Duplicate filename protection:** Avoids overwriting previously received files.
- **Incomplete transfer cleanup:** Uses temporary files and removes incomplete transfers.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Networking | TCP/IP, Socket Programming |
| File integrity | SHA-256, hashlib |
| Laptop environment | Windows, VS Code |
| Mobile environment | Android, Termux |
| Network simulation | Cisco Packet Tracer |

## Project Architecture

The project uses three separate TCP ports:

| Port | Function |
|---|---|
| 5000 | Text messaging |
| 5001 | Android-to-laptop file transfer |
| 5002 | Laptop-to-Android file transfer |

Both devices must be connected to the same Wi-Fi network and be able to communicate with each other.

## Project Structure

```text
LAN-Communication-and-File-Sharing-System/
│
├── android_client/
│   ├── client.py
│   ├── file_sender.py
│   └── file_receiver.py
│
├── client/
│   ├── client.py
│   └── file_sender.py
│
├── server/
│   ├── server.py
│   └── file_server.py
│
├── LAN_Network_Topology.pkt
├── README.md
└── .gitignore
```

## Setup and Execution

### Requirements

- Python 3 installed on Windows.
- Termux installed on Android.
- Both devices connected to the same Wi-Fi network.
- Network firewall configured to permit the required TCP connections.

### 1. Start the laptop messaging server

Activate the virtual environment in PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Run:

```powershell
python .\server\server.py
```

### 2. Start Android messaging

In Termux:

```bash
python client.py
```

Enter the laptop's current Wi-Fi IP address when prompted.

### 3. Android to laptop file transfer

On the laptop:

```powershell
python .\server\file_server.py
```

On Android:

```bash
python file_sender.py
```

Enter the laptop IP address and the Android file path when prompted.

### 4. Laptop to Android file transfer

On Android:

```bash
python file_receiver.py
```

On the laptop:

```powershell
python .\client\file_sender.py
```

Enter the Android phone's current Wi-Fi IP address and the laptop file path when prompted.

**Note:** Update or enter the current device IP addresses after reconnecting to Wi-Fi if they have changed.

## File Integrity Verification

The sender calculates the SHA-256 hash of the original file and transmits it with the file metadata.

The receiver independently calculates the SHA-256 hash of the received file and compares both values.

- Matching hashes: File integrity verification passes.
- Different hashes: The receiver reports a verification failure and does not keep the incomplete or invalid file as the final file.

SHA-256 verification checks file integrity; it does not encrypt the transferred data.

## Testing and Results

The following tests were successfully performed:

| Test | Result |
|---|---|
| Android-to-laptop messaging | Successful |
| Laptop-to-Android messaging | Successful |
| Android-to-laptop image transfer | Successful |
| Laptop-to-Android image transfer | Successful |
| Android-to-laptop PDF transfer | Successful |
| Laptop-to-Android PDF transfer | Successful |
| SHA-256 verification | Passed |
| Unavailable receiver handling | Connection timeout reported |

## Cisco Packet Tracer Simulation

A separate LAN topology was designed using one Cisco 2960 switch and three PCs.

Static IP addressing and connectivity were configured, and successful ping tests were performed to demonstrate communication within the simulated LAN.

The Packet Tracer simulation is a separate demonstration of LAN concepts; actual file transfer and messaging were implemented between the Android phone and Windows laptop over Wi-Fi.

## Learning Outcomes

- Understanding TCP client-server communication.
- Implementing socket programming in Python.
- Working with IP addresses and TCP ports.
- Transferring binary files over a network.
- Implementing SHA-256 file integrity verification.
- Testing communication and connection failure scenarios.

## Author

Developed as an individual networking project to explore practical LAN communication and file-sharing concepts.