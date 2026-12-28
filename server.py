import socket
import threading

HOST = "0.0.0.0"      # listen on all network interfaces
PORT = 8080           # 5000 + X (X = 40)

clients = {}          # username -> socket

def broadcast(message, sender=None):
    for user, sock in list(clients.items()):
        if user != sender:
            try:
                sock.sendall(message.encode())
            except Exception:
                remove_client(user)

def remove_client(username):
    if username in clients:
        clients.pop(username)
        broadcast(f"CHAT|SERVER|{username} has left the chat\n")
        broadcast(f"USERS|{','.join(clients.keys())}\n")

def handle_client(conn, addr):
    username = None
    try:
        data = conn.recv(1024).decode().strip()
        if not data.startswith("JOIN|"):
            conn.sendall(b"ERROR|400|First message must be JOIN\n")
            conn.close()
            return

        parts = data.split("|")
        username = parts[2] if len(parts) >= 3 else None

        if not username:
            conn.sendall(b"ERROR|400|Invalid JOIN format\n")
            conn.close()
            return

        if username in clients:
            conn.sendall(b"ERROR|409|Username already taken\n")
            conn.close()
            return

        clients[username] = conn
        print(f"[+] {username} connected from {addr}")
        broadcast(f"CHAT|SERVER|{username} joined the chat\n", username)
        broadcast(f"USERS|{','.join(clients.keys())}\n")

        while True:
            data = conn.recv(1024).decode().strip()
            if not data:
                break

            if data.startswith("CHAT|"):
                print(f"[CHAT] {data}")
                broadcast(data + "\n", username)

            elif data.startswith("PRIV|"):
                p = data.split("|", 3)
                if len(p) < 4:
                    conn.sendall(b"ERROR|400|Usage: PRIV|from|to|text\n")
                else:
                    _, sender, target, text = p
                    if target in clients:
                        clients[target].sendall(f"PRIV|{sender}|{text}\n".encode())
                    else:
                        conn.sendall(b"ERROR|404|User not online\n")

            elif data.startswith("USERS|"):
                online = ",".join(clients.keys())
                conn.sendall(f"USERS|{online}\n".encode())

            elif data.startswith("LEAVE|"):
                break
            else:
                conn.sendall(b"ERROR|400|Unknown message type\n")

    except Exception as e:
        print(f"[!] Error with {username or addr}: {e}")
    finally:
        if username:
            print(f"[-] {username} disconnected")
            remove_client(username)
        conn.close()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"The Enclave Chat server listening on port {PORT}...")
    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    main()