import socket 

def chat_client(host='127.0.0.1', port=12345): 
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((host, port))
    print("Type your messages. Type 'bye' to quit.")
    
    while True:
        msg = input('Client: ')
        s.sendall(msg.encode())
        
        if msg.lower() == 'bye':
            break
        
        data = s.recv(1024)
        print('Server says:', data.decode())

        if data.decode().strip().lower() == 'bye':
            break
    
    s.close()

if __name__ == "__main__":
    chat_client()
