import socket
import threading
from encryption import encrypt_message, decrypt_message

HOST = '0.0.0.0'
PORT = 5555

clients = []

def handle_client(client_socket, address):
    print(f"[NEW CONNECTION] {address} connected.")
    
    while True:
        try:
            encrypted_message = client_socket.recv(1024)
            if not encrypted_message:
                break

            message = decrypt_message(encrypted_message)
            print(f"[{address}] {message}")

            # Log message
            with open("chat_log.txt", "a") as log_file:
                log_file.write(f"{address}: {message}\n")

            # Broadcast to other clients
            for client in clients:
                if client != client_socket:
                    client.send(encrypt_message(message))

        except:
            break

    clients.remove(client_socket)
    client_socket.close()
    print(f"[DISCONNECTED] {address} disconnected.")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[LISTENING] Server running on port {PORT}")

    while True:
        client_socket, address = server.accept()
        clients.append(client_socket)

        thread = threading.Thread(target=handle_client, args=(client_socket, address))
        thread.start()

if __name__ == "__main__":
    start_server()
