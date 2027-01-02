import socket
from modules.port_scan import parse_ports


def scan_port(host, port, timeout=1.5):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(timeout)

    try:
        sock.connect((host, port))
        sock.send(b"")

        try:
            sock.recv(1024)
            return "open"

        except socket.timeout:
            return "open|filtered"

    except ConnectionRefusedError:
        return "closed"

    except OSError:
        return "filtered"

    finally:
        sock.close()


def run(target, ports_str):
    try:
        ports = parse_ports(ports_str)

    except ValueError as error:
        print(f"Ports list error: {error}")
        return

    try:
        ip = socket.gethostbyname(target)

    except socket.gaierror:
        print(f"Can't resolve hostname: {target}")
        return

    print(f"\nUDP scanning {target} ({ip})")
    print("-" * 35)

    for port in ports:
        status = scan_port(ip, port)
        print(f"{port}/udp {status}")

    print("-" * 35)
    print("UDP scan completed.")

