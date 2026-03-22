import socket
from dotenv import load_dotenv
import os 

load_dotenv()

SERVER_IP = os.getenv("SERVER_IP")
SERVER_PORT = int(os.getenv("SERVER_PORT"))

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as http_server:
        http_server.bind((SERVER_IP, SERVER_PORT))
        http_server.listen()
        while True:
            print("Waiting for connection ...")
            clientSocket, address = http_server.accept()
            print(f"HTTP recieved from {address}:-")
            request = clientSocket.recv(1024)
            print(f"Request says:-\n{request.decode()}")
            clientSocket.send(b'HTTP/1.1 200 OK\r\n\r\n <html><body><h1>Hello from Sandeep-Singh27</h1></body></html>\r\n')
            clientSocket.close()

except socket.error as error:
    print(f"[Error] says {str(error)}")