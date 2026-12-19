import socket

def parse_ports(ports_str):
    ports = []
    for part in ports_str.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-")
            ports.extend(range(int(start), int(end) + 1))
        else:
            ports.append(int(part))
    for p in ports:
        if not 1 <= p <= 65535:
            raise ValueError(f"Port not in diapason 1-65535: {p}")
    return ports

def scan_port(host, port, timeout=1.0):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((host, port))
        return "open" if result == 0 else "closed"
    except socket.timeout:
        return "filtred"
    finally:
        sock.close()

def run(target, ports_str):
    try:
        ports = parse_ports(ports_str)
    except ValueError as e:
        print(f"Ports list error: {e}")
        return
    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"Can't accept name: {target}")
        return

    print(f"Scaning {target} ({ip})")
    for port in ports:
        status = scan_port(ip, port)
        print(f"{port}/tcp {status}")
