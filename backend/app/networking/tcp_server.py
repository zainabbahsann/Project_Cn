
import socket
import threading

HOST = "0.0.0.0"
PORT = 9000


def get_local_ips():
    """Find the IPv4 addresses assigned to this computer."""
    hostname = socket.gethostname()
    addresses = socket.gethostbyname_ex(hostname)[2]
    return set(addresses) | {"127.0.0.1"}


def handle_client(client_socket, client_address):
    client_ip = client_address[0]
    local_ips = get_local_ips()

    if client_ip in local_ips:
        response = "LOCAL"
    else:
        response = "REMOTE"

    print(f"Client connected: {client_address}")
    print(f"Client IP: {client_ip}")
    print(f"Response: {response}")

    try:
        client_socket.sendall(response.encode("utf-8"))
    except ConnectionError:
        print("Connection error with client.")

    finally:
        client_socket.close()
        print(f"Client disconnected: {client_address}")


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind((HOST, PORT))
    server.listen(5)

    print(f"TCP server listening on {HOST}:{PORT}")
    print(f"Local IP addresses: {get_local_ips()}")
    print("Waiting for clients...")

    try:
        while True:
            client_socket, client_address = server.accept()

            thread = threading.Thread(
                target=handle_client,
                args=(client_socket, client_address),
                daemon=True,
            )
            thread.start()

    except KeyboardInterrupt:
        print("\nTCP server shutting down.")

    finally:
        server.close()


if __name__ == "__main__":
    start_server()
