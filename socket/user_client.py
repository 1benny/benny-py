import socket
import threading
import subprocess
import json

HOST = "192.168.0.181"
PORT = 4444

APPROVED_COMMANDS = {
    "hostname": ["hostname"],
    "whoami": ["whoami"],
    "uptime": ["uptime"],
    "disk": ["df", "-h"],
    "memory": ["free", "-h"]
}

def execApproved(request):
    request = request.strip().lower()
    command = APPROVED_COMMANDS.get(request.strip())
    print(f"\n{command}\n")

    print(f"Received request: {request!r}")
    print(f"Resolved command: {command!r}")


    if command is None:
        return "error: command not approved"

    try:
        print("starting process...")
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        print(f"started process PID: {process.pid}")

        stdout, stderr = process.communicate(timeout=10)

        print(f"exit code: {process.returncode}")
        print(f"STDOUT: {stdout!r}")
        print(f"STDERR: {stderr!r}")

        return {
            "exit code": process.returncode,
            "stdout": stdout,
            "stderr": stderr
        }

    except subprocess.TimeoutExpired:
        process.kill()
        process.communicate()
        return "error: process timed out"
    except OSError as error:
        return f"error: {error}"

def receive_messages(client):
    while True:
        try:
            line = reader.readlines()

            if not data:
                print("\n[host disconnected]")
                break

#            process = data.decode().rstrip()
#            subprocess.Popen(process,
#                             stdin=subprocess.PIPE,
#                             stdout=subprocess.PIPE,
#                             stderr=subprocess.PIPE,
#                             text=True)

            print(f"\n[host] {data.decode().rstrip()}")
            if (data.decode().rstrip()) in APPROVED_COMMANDS:
                print("its in there")

                result = execApproved(request=data.decode("utf-8").strip())
    
                response = json.dumps(result).encode("utf-8") + b"\n"

                client.sendall(response)


        except OSError:
            break

def send_messages(client):
    while True:
        try:
            message = input("[client] ")
            if message.lower() == "exit":
                client.shutdown(socket.SHUT_RDWR)
                break

            client.sendall((message).encode())
        except (OSError, EOFError, KeyboardInterrupt):
            break




client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print(f"connecting to {HOST}:{PORT}...")
client.connect((HOST, PORT))

print("connection good")
    
client.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_KEEPALIVE,
    1
)

receiver = threading.Thread(
    target=receive_messages,
    args=(client,),
    daemon=True
)

receiver.start()
send_messages(client)