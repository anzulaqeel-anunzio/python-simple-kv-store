# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import socket
import threading

# Global store
STORE = {}

def handle_client(client_socket):
    with client_socket:
        while True:
            try:
                data = client_socket.recv(1024)
                if not data:
                    break
                
                command = data.decode('utf-8').strip()
                if not command:
                    continue
                
                parts = command.split()
                cmd = parts[0].upper()
                
                response = "ERROR\n"
                
                if cmd == "SET" and len(parts) >= 3:
                    key = parts[1]
                    value = " ".join(parts[2:])
                    STORE[key] = value
                    response = "OK\n"
                    
                elif cmd == "GET" and len(parts) == 2:
                    key = parts[1]
                    val = STORE.get(key)
                    if val:
                        response = f"{val}\n"
                    else:
                        response = "(nil)\n"
                        
                elif cmd == "DELETE" and len(parts) == 2:
                    key = parts[1]
                    if key in STORE:
                        del STORE[key]
                        response = "OK\n"
                    else:
                        response = "(nil)\n"
                
                elif cmd == "QUIT":
                    break
                    
                client_socket.sendall(response.encode('utf-8'))
                
            except Exception as e:
                print(f"Error: {e}")
                break

def start_server(host='localhost', port=5000):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(5)
    print(f"Server listening on {host}:{port}")
    
    while True:
        client, addr = server.accept()
        print(f"Accepted connection from {addr}")
        client_handler = threading.Thread(target=handle_client, args=(client,))
        client_handler.start()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
