import socket
import sys
import concurrent.futures
from datetime import datetime

def scan_port(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((host, port))
    s.close()
    return port, result == 0

def scan_range(host, start_port, end_port):
    print(f"\n[*] Target    : {host}")
    print(f"[*] Port range: {start_port} - {end_port}")
    print(f"[*] Started   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 45)
    open_ports = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
        futures = {executor.submit(scan_port, host, p): p for p in range(start_port, end_port + 1)}
        for future in concurrent.futures.as_completed(futures):
            port, is_open = future.result()
            if is_open:
                open_ports.append(port)
                print(f"    [+] Port {port:<6} OPEN")
    print("-" * 45)
    print(f"[*] Done. {len(open_ports)} open port(s) found.\n")
    return sorted(open_ports)

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    scan_range(target, 1, 1024)
