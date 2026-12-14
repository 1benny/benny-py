import socket

HOST = "192.168.20.21"
PORT = 4444

#PAYLOAD = b'subprocess.Popen(["open", "~/Desktop"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)'

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen(1)

    print(f"Listening on {HOST}:{PORT}")
    print("Waiting for client to reach out.")

    conn, addr = server.accept()

    with conn:
        print(f"Connected by {addr}")

        data = conn.recv(1024)
        print(f"Received: {data.decode()}")

        conn.sendall(b"Hey")