import socket 
SERVER_IP = '127.0.0.1' 
SERVER_PORT = 5005 
BUFFER_SIZE = 1024 
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) 
sock.bind((SERVER_IP, SERVER_PORT)) 
print(f"UDP chat server listening on {SERVER_IP}:{SERVER_PORT}") 
while True: 
data, addr = sock.recvfrom(BUFFER_SIZE) 
msg = data.decode() 
print(f"Client: {msg}") 
if msg.lower() == "bye": 
print("Chat ended by client.") 
break 
reply = input("Server: ") 
sock.sendto(reply.encode(), addr) 
if reply.lower() == "bye": 
print("Chat ended by server.") 
break 
sock.close() 
