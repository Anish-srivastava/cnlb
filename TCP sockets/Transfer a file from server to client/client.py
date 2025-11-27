import socket

def get_file(host='127.0.0.1', port=12345, filename='received.txt'):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((host, port))
    
    s.sendall(b'GETFILE')
    status = s.recv(1024)

    if status == b'FILE_FOUND':
        with open(filename, 'wb') as f:
            while True:
                data = s.recv(1024)
                if b'__END__' in data:
                    f.write(data.replace(b'__END__', b''))  # remove ending flag
                    break
                f.write(data)
        print('File received and saved as', filename)
    else:
        print('File not found on server.')

    s.close()

if __name__ == "__main__":
    get_file()
