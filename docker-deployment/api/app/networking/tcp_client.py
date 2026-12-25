
import socket

HOST = "192.168.0.102"
PORT = 9000


def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))
        print("Connected to TCP server!")

        response = client.recv(1024).decode("utf-8")
        print(f"Server response: {response}")

    except ConnectionError as error:
        print(f"Connection failed: {error}")

    finally:
        client.close()
        print("Client disconnected.")


if __name__ == "__main__":
    start_client()
