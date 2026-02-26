# Encrypted Chat Application

## Description
This project is a secure client-server chat application built using Python.
Messages are encrypted using AES (CBC mode) before transmission.

## Features
- AES Encryption (Symmetric Key)
- TCP Socket Communication
- Multi-client support using threading
- Secure message logging
- Pre-shared key implementation

## Technologies Used
- Python
- Cryptography Library
- Socket Programming

## How to Run

1. Start Server:
   python3 server.py

2. Start Client:
   python3 client.py

Open multiple clients to simulate multiple users.

## Security Implementation
- AES-128 Encryption
- CBC Mode with random IV
- PKCS7 Padding
