import socket 
SERVER_IP = '127.0.0.1' 
SERVER_PORT = 5005 
BUFFER_SIZE = 1024 
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) 
while True: 
msg = input("Client: ") 
client_socket.sendto(msg.encode(), (SERVER_IP, SERVER_PORT)) 
if msg.lower() == "bye": 
print("Chat ended by client.") 
break 
data, addr = client_socket.recvfrom(BUFFER_SIZE) 
reply = data.decode() 
print(f"Server: {reply}") 
if reply.lower() == "bye": 
print("Chat ended by server.") 
break 
client_socket.close()