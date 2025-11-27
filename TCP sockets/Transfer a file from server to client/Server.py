import socket
import os

def start_server(host='127.0.0.1', port=12345, filename='sample.txt'):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)   # avoid port busy error
    s.bind((host, port))
    s.listen(1)
    print(f"Server listening on {host}:{port}")

    conn, addr = s.accept()
    print(f"Connected by {addr}")

    command = conn.recv(1024).decode()

    if command == 'GETFILE':
        if os.path.exists(filename):
            conn.sendall(b'FILE_FOUND')
            with open(filename, 'rb') as f:
                while True:
                    data = f.read(1024)
                    if not data:
                        break
                    conn.sendall(data)
            conn.sendall(b'__END__')
        else:
            conn.sendall(b'FILE_NOT_FOUND')

    conn.close()
    s.close()

if __name__ == "__main__":
    # Create file if not exists
    with open('sample.txt', 'w') as f:
        f.write('This is a sample file for transfer via TCP socket.')
    start_server()
