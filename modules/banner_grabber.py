# modules/banner_grabber.py

import socket

def grab_banner(target, port):
    try:
        sock = socket.socket()
        sock.settimeout(2)
        sock.connect((target, port))
        banner = sock.recv(1024).decode().strip()
        return banner
    except Exception as e:
        return None
    finally:
        sock.close()

def run_banner_grabber():
    target = input("\nEnter target IP or hostname: ")
    port = int(input("Enter port to grab banner from: "))

    print(f"\n[+] Connecting to {target}:{port}...\n")
    banner = grab_banner(target, port)

    if banner:
        print(f"\033[92m[+] Banner Found:\033[0m {banner}")
    else:
        print("\033[91m[-] No banner received (service may not send one)\033[0m")
