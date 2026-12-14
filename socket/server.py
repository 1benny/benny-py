import socket
import threading
import json

HOST = "192.168.0.181"
PORT = 4444

def receive_messages(reader):
    while True:
        try:
            line = reader.readlines()

            if not line:
                print("\n[user machine disconnected]")
                break

            line = line.rstrip("\n")
            try:
                response = json.loads(line)

                if isinstance(response, dict) and "stdout" in response:
                    print("\n[EXECUTION RESULTS]")
                    print(f"exit code: {response.get('exit code')}")
                    print(f"STDOUT:\n{response.get('stdout', '')}")
                    print(f"STDERR:\n{response.get('stderr', '')}")

                else:
                    print(f"\n[user] {line}")
            except json.JSONDecodeError:
                print(f"\n[user] {line}")
        except (OSError, ValueError):
            break



def send_messages(conn):
    while True:
        try:
            message = input("[host] ")
            if message.lower() == "exit":
                conn.shutdown(socket.SHUT_RDWR)
                break

            conn.sendall((message + "\n").encode("utf-8"))
        except (OSError, EOFError, KeyboardInterrupt):
            break


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)

    print(f"Listening on {HOST}:{PORT}")

    conn, addr = server.accept()

    print(f"connected by {addr}")


    with conn:
        reader = conn.makefile("r", encoding="utf-8")
    
        receiver = threading.Thread(
            target=receive_messages,
            args=(reader,),
            daemon=True
        )
        
        receiver.start()
        send_messages(conn)

        reader.close()