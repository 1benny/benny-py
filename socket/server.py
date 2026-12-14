import socket
import threading

HOST = "192.168.20.21"
PORT = 4444

def receive_messages(conn):
    while True:
        try:
            data = conn.recv(4096)

            if not data:
                print("\n[user machine disconnected]")
                break

            print(f"\n#[user] {data.decode().strip()}\n#")
        except OSError:
            break

def send_messages(conn):
    while True:
        try:
            message = input("[host] ")
            if message.lower() == "exit":
                conn.shutdown(socket.SHUT_RDWR)
                break

            conn.sendall((message + "\n").encode())
        except (OSError, EOFError, KeyboardInterrupt):
            break
#
#
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)

    print(f"Listening on {HOST}:{PORT}")

    conn, addr = server.accept()

    with conn:
        receiver = threading.Thread(
            target=receive_messages,
            args=(conn,),
            daemon=True
        )
        
        receiver.start()
        send_messages(conn)