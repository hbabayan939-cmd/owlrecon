from pathlib import Path

def run(file_path, top=False, bottom=False):
    path = Path(file_path)

    if not path.exists():
        print(f"[!] File not found: {file_path}")
        return
    try:
        with path.open("r", encoding="utf-8", errors="replace") as file:
            lines = file.readlines()
    except PermissionError:
        print(f"[!] Permission denied.")
        return
    except OSError as error:
        print(f"[!] Error: {error}")
        return
 
    if top:
        start, end = 0, 250
    else:
        start, end = 250, 500
    selected = lines[start:end]

    if not selected:
        print("[!] No lines available in this range.")
        return

    print(f"\n--- {path} | Lines {start + 1}-{start + len(selected)} ---\n")

    for number, line in enumerate(selected, start=start + 1):
        print(f"{number:04d} | {line}", end="")
        print("\n")
