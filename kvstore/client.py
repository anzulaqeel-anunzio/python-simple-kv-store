# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import socket

def start_client(host='localhost', port=5000):
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((host, port))
        print(f"Connected to {host}:{port}")
        print("Type commands (SET key val, GET key, DELETE key, QUIT):")
        
        while True:
            cmd = input("> ")
            if not cmd:
                continue
            
            client.sendall(cmd.encode('utf-8'))
            
            if cmd.strip().upper() == "QUIT":
                break
                
            response = client.recv(1024)
            print(response.decode('utf-8').strip())
            
    except ConnectionRefusedError:
        print("Error: Could not connect to server. Is it running?")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        client.close()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
