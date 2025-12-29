import socket

HOST = "0.0.0.0"
PORT = 9000


def collatz_steps(n: int) -> int:
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen(1)

        print(f"Server listening on port {PORT}")

        conn, addr = server_socket.accept()
        with conn:
            print(f"Connected by {addr}")

            data = conn.recv(1024).decode().strip()
            N = int(data)

            total_steps = 0
            for i in range(1, N + 1):
                total_steps += collatz_steps(i)

            avg_steps = total_steps / N
            conn.sendall(str(avg_steps).encode())

            print("Result sent, connection closed")


if __name__ == "__main__":
    main()