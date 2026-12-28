import socket
import threading
import time

PORT = 8080

def receive(sock):
    while True:
        try:
            data = sock.recv(1024).decode().strip()
            if not data:
                print("\n[!] Server closed the connection.")
                break
            print(f"\n<< {data}")
        except Exception:
            print("\n[!] Connection lost.")
            break

def main():
    server_ip = input("Enter server IP: ").strip()
    role = input("Enter role (GUARD/OFFICE/MAINT/RESIDENT): ").strip().upper()

    allowed_prefix = {
        "GUARD": "Gate",
        "MAINT": "Maint",
        "OFFICE": "Office",
        "RESIDENT": "Res"
    }

    if role not in allowed_prefix:
        print("[!] Invalid role. Use GUARD/OFFICE/MAINT/RESIDENT")
        return

    username = input(f"Enter username (must start with {allowed_prefix[role]}): ").strip()

    if not username.startswith(allowed_prefix[role]):
        print(f"[!] Username must start with {allowed_prefix[role]} for role {role}")
        return

    if not username.isalnum():
        print("[!] Username must be letters/numbers only")
        return

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((server_ip, PORT))
    except Exception:
        print("[!] Server not reachable. Check IP and Wi-Fi/hotspot, then retry.")
        return

    sock.sendall(f"JOIN|{role}|{username}\n".encode())
    time.sleep(0.3)
    threading.Thread(target=receive, args=(sock,), daemon=True).start()

    print("Connected. Commands:")
    print("  /users                - list online users")
    print("  /msg <user> <text>    - private message")
    print("  /quit                 - exit")
    print("Type your message and press Enter:")

    while True:
        msg = input("> ")
        if not msg.strip():
            print("[!] Empty message not sent.")
            continue
        if msg == "/quit":
            sock.sendall(f"LEAVE|{username}\n".encode())
            break
        elif msg == "/users":
            sock.sendall(b"USERS|\n")
        elif msg.startswith("/msg "):
            parts = msg.split(" ", 2)
            if len(parts) < 3:
                print("[!] Usage: /msg <user> <text>")
            else:
                sock.sendall(f"PRIV|{username}|{parts[1]}|{parts[2]}\n".encode())
        else:
            sock.sendall(f"CHAT|{username}|{msg}\n".encode())

    sock.close()

if __name__ == "__main__":
    main()