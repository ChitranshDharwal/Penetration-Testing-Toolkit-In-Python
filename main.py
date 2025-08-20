# main.py

import sys
from modules import port_scanner, banner_grabber, dir_fuzzer, brute_forcer
def display_menu():
    print("\033[96m=== Penetration Testing Toolkit ===\033[0m")
    print("1. Port Scanner")
    print("2. Brute Forcer")
    print("3. Directory Fuzzer")
    print("4. Banner Grabber")
    print("5. Exit")

def main():
    while True:
        display_menu()
        choice = input("Select an option: ")

        if choice == "1":
            port_scanner.run_port_scanner()
            
        elif choice == "2":
            brute_forcer.run_brute_forcer()
            
        elif choice == "3":
            dir_fuzzer.run_directory_fuzzer()
            
        elif choice == "4":
            banner_grabber.run_banner_grabber()   
            
        elif choice == "5":
            print("Goodbye!")
            sys.exit(0)
            
        else:
            print("\033[91mInvalid option, please try again.\033[0m")

if __name__ == "__main__":
    main()
