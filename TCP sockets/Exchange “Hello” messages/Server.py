import socket 

def start_server(host='127.0.0.1', port=12345):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
    s.bind((host, port)) 
    s.listen(1) 
    print(f"Server listening on {host}:{port}") 
    conn, addr = s.accept() 
    print(f"Connected by {addr}") 
    
    while True: 
        data = conn.recv(1024) 
        msg = data.decode().strip() 
        print('Client:', msg) 
        if msg.lower() == 'bye': 
            conn.sendall(b'bye') 
            break 
        reply = input('Server: ') 
        conn.sendall(reply.encode()) 
        if reply.lower() == 'bye': 
            break 
    
    conn.close() 
    s.close() 

if __name__ == "__main__": 
    start_server()