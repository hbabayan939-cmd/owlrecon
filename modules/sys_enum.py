import getpass
import platform
from datetime import datetime
from pathlib import Path

def get_memory_info():
    meminfo = Path("/proc/meminfo")
    if not meminfo.exists():
        return None
    memory = {}
    try:
        for line in meminfo.read_text().splitlines():
            key, value = line.split(":", 1)
            memory[key] = int(value.strip().split()[0]) * 1024
    except (ValueError, OSError):
        return None

    total = memory.get("MemTotal") 
    available = memory.get("MemAvailable")
    if total is None or available is None:
        return None
    used = total - available
    return {
        "total": total,
        "used": used,
        "available": available
    }

def format_bytes(size):
    units = ["B", "KB", "MB", "GB", "TB"]
    for unit in units:
        if size < 1024 or unit == "TB":
            return f"{size:.2f}{unit}"
        size /= 1024
        return f"{size:.2f} TB"

def run():
    print("======= SystemInfo =======")

    print(f"Username: {getpass.getuser()}")
    print(f"Hostname: {platform.node()}")
    print(f"Kernel: {platform.release()}")
    print(f"Architecture: {platform.machine()}")
    print(f"Date: {datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %Z')}")

    print("\n======= MemoryInfo =======")

    memory = get_memory_info()
    if memory is None:
        print("Memory information unavailable.")
        return
    print(f"Total: {format_bytes(memory['total'])}")
    print(f"Used: {format_bytes(memory['used'])}")
    print(f"Available: {format_bytes(memory['available'])}")

