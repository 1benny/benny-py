import socket
import threading
import subprocess as sub

HOST = "192.168.20.21"
PORT = 4444

def startListener():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((HOST, PORT))
        server.listen(1)

        print(f"listening for client on {HOST}:{PORT}")

        conn, addr = server.accept()

        with conn:
            print(f"listener at {addr} connected")
            data = conn.recv(4096).decode().strip()
            
            print(f"received >> {data}")
            conn.sendall(b"\nhost waiting\n...")



try:
    startListener()
except KeyboardInterrupt:
    print("\n")
    exit(1)

