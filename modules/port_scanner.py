# modules/port_scanner.py

import socket
import threading
from queue import Queue

print_lock = threading.Lock()  # prevent jumbled output

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown"
            with print_lock:
                print(f"\033[92m[OPEN]\033[0m Port {port} ({service})")
        sock.close()
    except:
        pass

def threader(target, q):
    while True:
        port = q.get()
        scan_port(target, port)
        q.task_done()

def run_port_scanner():
    target = input("\nEnter target IP or hostname: ")
    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))
    threads = int(input("Enter number of threads (e.g. 50): "))

    print(f"\n[+] Scanning {target} from port {start_port} to {end_port}...\n")

    # queue for ports
    q = Queue()

    # create worker threads
    for _ in range(threads):
        t = threading.Thread(target=threader, args=(target, q))
        t.daemon = True
        t.start()

    # add ports to queue
    for port in range(start_port, end_port + 1):
        q.put(port)

    q.join()
    print("\n\033[96m[+] Scan completed!\033[0m")
