
import socket
import time
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        result = sock.connect_ex((target, port))
        sock.close()

        if result == 0:
            return port

    except socket.error:
        pass

    return None


def main():
    target = input("Target IP: ")

    start_port = int(input("Start port: "))
    end_port = int(input("End port: "))

    if not (1 <= start_port <= end_port <= 65535):
        print("[!] Invalid port range!")
        return

    open_ports = []
    total_ports = end_port - start_port + 1

    start_time = time.time()

    print("\n" + "=" * 45)
    print(f"Target: {target}")
    print(f"Started: {datetime.now()}")
    print("=" * 45)

    try:
        with ThreadPoolExecutor(max_workers=50) as executor:

            futures = {
                executor.submit(scan_port, target, port): port
                for port in range(start_port, end_port + 1)
            }

            for completed, future in enumerate(
                as_completed(futures), start=1
            ):
                port = future.result()

                if port is not None:
                    open_ports.append(port)
                    print(f"[+] PORT {port}: OPEN")

                print(
                    f"\rProgress: {completed}/{total_ports}",
                    end=""
                )

    except KeyboardInterrupt:
        print("\n[!] Scan interrupted!")
        return

    duration = time.time() - start_time

    print("\n\n" + "=" * 45)
    print("SCAN COMPLETED")
    print(f"Open ports: {len(open_ports)}")
    print(f"Duration: {duration:.2f} seconds")
    print("=" * 45)

    with open("scan_results.txt", "w") as file:
        file.write(f"Target: {target}\n")
        file.write(f"Date: {datetime.now()}\n")
        file.write("Open ports:\n")

        for port in sorted(open_ports):
            file.write(f"Port {port}: OPEN\n")

    print("[+] Results saved to scan_results.txt")


if __name__ == "__main__":
    main()
