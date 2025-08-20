# modules/directory_fuzzer.py

import requests
import threading
from queue import Queue

def run_directory_fuzzer():
    print("\n\033[93m[+] Starting Advanced Directory Fuzzer...\033[0m")
    target = input("Enter target URL (e.g., http://example.com): ").strip()

    # Ensure URL doesn’t end with /
    if target.endswith("/"):
        target = target[:-1]

    # Ask user for wordlist
    wordlist_file = input("Enter wordlist path (or press Enter for default): ").strip()
    if wordlist_file == "":
        # Small default wordlist
        wordlist = ["admin", "login", "uploads", "images", "dashboard", "config", "server-status"]
    else:
        try:
            with open(wordlist_file, "r") as f:
                wordlist = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print("\033[91m[ERROR] Wordlist file not found!\033[0m")
            return

    q = Queue()
    for word in wordlist:
        q.put(word)

    def worker():
        while not q.empty():
            path = q.get()
            url = f"{target}/{path}"
            try:
                response = requests.get(url, timeout=5)
                status = response.status_code

                if status == 200:
                    print(f"\033[92m[FOUND] {url} (200 OK)\033[0m")
                elif status in [301, 302]:
                    print(f"\033[94m[REDIRECT] {url} ({status})\033[0m")
                elif status == 403:
                    print(f"\033[91m[FORBIDDEN] {url} (403)\033[0m")
                # You can show all responses if you want:
                # else:
                #     print(f"[{status}] {url}")

            except requests.RequestException:
                pass
            q.task_done()

    # Launch threads
    threads = []
    thread_count = 20  # number of parallel workers
    for _ in range(thread_count):
        t = threading.Thread(target=worker)
        t.daemon = True
        t.start()
        threads.append(t)

    q.join()  # wait for all tasks
    print("\n\033[93m[+] Directory fuzzing complete!\033[0m")
