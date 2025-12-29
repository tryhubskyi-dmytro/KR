import socket
import os

SERVER_HOST = os.getenv("SERVER_HOST")
SERVER_PORT = int(os.getenv("SERVER_PORT"))
COLLATZ_COUNT = os.getenv("COLLATZ_COUNT")

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        client_socket.sendall(COLLATZ_COUNT.encode())

        result = client_socket.recv(1024).decode()
        print(f"Average Collatz steps for N={COLLATZ_COUNT}: {result}")

if __name__ == "__main__":
    main()
