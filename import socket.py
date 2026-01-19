import socket
from datetime import datetime
import json

def handle_request(request_data):
    """Обрабатывает HTTP‑запрос и формирует ответ."""
    lines = request_data.split('\r\n')
    if not lines:
        return None

    
    first_line = lines[0].strip()
    parts = first_line.split()
    if len(parts) < 3:
        return None

    method, path, http_version = parts[0], parts[1], parts[2]

   
    current_time = datetime.utcnow().strftime('%a, %d %b %Y %H:%M:%S GMT')

    
    if path == '/':
        response_body = '<h1>Hello, Web!</h1>'
        headers = [
            'HTTP/1.1 200 OK',
            f'Date: {current_time}',
            'Content-Type: text/html; charset=utf-8',
            f'Content-Length: {len(response_body)}',
            'Connection: close',
            '', ''
        ]
        response = '\r\n'.join(headers) + response_body

    elif path == '/about':
        response_body = '<h1>About Me</h1><p>This is a simple web server written in Python using sockets.</p>'
        headers = [
            'HTTP/1.1 200 OK',
            f'Date: {current_time}',
            'Content-Type: text/html; charset=utf-8',
            f'Content-Length: {len(response_body)}',
            'Connection: close',
            '', ''
        ]
        response = '\r\n'.join(headers) + response_body

    elif path == '/api/info':
        response_data = {"student": "Ivan", "grade": 5}
        response_body = json.dumps(response_data, ensure_ascii=False)
        headers = [
            'HTTP/1.1 200 OK',
            f'Date: {current_time}',
            'Content-Type: application/json; charset=utf-8',
            f'Content-Length: {len(response_body)}',
            'Connection: close',
            '', ''
        ]
        response = '\r\n'.join(headers) + response_body

    else:
        response_body = '<h1>404 Not Found</h1><p>The requested URL was not found on this server.</p>'
        headers = [
            'HTTP/1.1 404 Not Found',
            f'Date: {current_time}',
            'Content-Type: text/html; charset=utf-8',
            f'Content-Length: {len(response_body)}',
            'Connection: close',
            '', ''
        ]
        response = '\r\n'.join(headers) + response_body

    return response

def run_server():
    """Запускает сервер на localhost:8080."""
    host = '127.0.0.1'
    port = 8080

    
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        server_socket.bind((host, port))
        server_socket.listen(5)
        print(f'Server running on http://{host}:{port}/')

        while True:
            
            client_socket, client_address = server_socket.accept()
            print(f'Connection from {client_address}')

            
            request_data = client_socket.recv(1024).decode('utf-8')
            if request_data:
                print(f'Request:\n{request_data}')

               
                response = handle_request(request_data)
                if response:
                    client_socket.sendall(response.encode('utf-8'))
                else:
                    client_socket.sendall(b'HTTP/1.1 400 Bad Request\r\n\r\n')

            client_socket.close()

    except KeyboardInterrupt:
        print('Server stopped.')
    finally:
        server_socket.close()

if __name__ == '__main__':
    run_server()
