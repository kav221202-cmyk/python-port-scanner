import socket
import argparse
import time

def scan_port (ip, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((ip, port))
    
    sock.close()
    
    if result == 0:
        try:
            service = socket.getservbyport(port)
        except OSError:
            service = "Unknown"

        print(f"Port {port} is OPEN - Service: {service}")
        return True
    return False
    
parser = argparse.ArgumentParser(description="Python Port Scanner")
parser.add_argument("target", help = "Target hostname or IP address")
parser.add_argument("start", type=int, help = "Starting Port")
parser.add_argument("end", type=int, help = "Ending Port")

args = parser.parse_args()

target = args.target
start = args.start
end = args.end

print("\n" + "=" *50)
print("          PYTHON PORT SCANNER")
print("=" * 50)
print(f"Target    : {target}")

try:
    ip = socket.gethostbyname(target)
    print(f"IP Address: {ip}")
except socket.gaierror:
    print(f"Error: Could not resolve hostnames.")
    exit()

if start < 1 or end > 65535 or start > end:
    print("Error: Invalid port range.")
    print("Ports must be between 1 and 65535.")
    exit()

print(f"Port Range: {start}--{end}")
print("\nStarting Scan...\n")

scan_start = time.time()

open_ports = []
for port in range (start, end + 1):
    if scan_port(ip, port):
        open_ports.append(port)

scan_end = time.time()
scan_time = scan_end - scan_start

print("\n" + "=" *50)
print("            SCAN COMPLETE")
print("=" * 50)
print(f"Ports Scanned: {end - start + 1}")
print(f"Open ports found: {len(open_ports)}")
print(f"Time Taken: {scan_time: 2f} seconds.")
print("=" * 50)

