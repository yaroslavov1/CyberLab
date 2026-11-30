
import socket
from datetime import datetime

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        result = sock.connect_ex((target, port))

        if result == 0:
            print(f"[+] Port {port}: OPEN")

        sock.close()

    except socket.error:
        pass


def main():
    target = input("Enter target IP: ")

    print("-" * 50)
    print(f"Scanning target: {target}")
    print(f"Started at: {datetime.now()}")
    print("-" * 50)

    for port in range(1, 1025):
        scan_port(target, port)

    print("\nScan completed!")


if __name__ == "__main__":
    main()
