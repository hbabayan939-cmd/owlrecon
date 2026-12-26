import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path

UNIT_TYPES = ("service", "socket", "timer", "mount", "target", "path", "scope", "all")

def parse_units (text: str) -> list[dict]:
    units = []
    for line in text.splitline():
        parts = line.split(None, 4)
        if len(parts) < 4:
            continue
        units.append ({
                "unit": parts[0],
                "load": parts[1],
                "active": parts[2],
                "sub": parts[3],
                "description": parts[4] if len(parts) == 5 else "",
            })
        return units

def collect (unit_type: str = "service", state: str = "running") -> dict:
    def fail (message: str) -> dict:
        return {"ok": False, "units": [], "error": message}

    if unit_type not in UNIT_TYPES:
        return fail(f"Unknown unit type: {unit_types}")

    systemctl = shutil.which("systemctl")
    if not systemctl or not Path("/run/system/system").is_dir():
        return fail(f"Systemd not runned in this system")

    cmd = [systemctl, "list-units", f"--state={state}", "--no-pager", "--no-legend", "--plain", "--full"]
    if unit_type != "all":
        cmd.append(f"--type={unit_type}")

    try:
        result = subprocess.run (cmd, capture_output=True, text=True, errors="replace", timeout=10, check=True, env={**os.environ, "LC_ALL": "C"},)
    except subprocess.TimeoutEcpired:
        return fail ("systemctl not answer at 10 sec.")
    except subprocess.CallProcessError as exc:
        return fail (exc.stderr.strip() or f"Error code {exc.retuncode}")
    except OSError as exc:
        return fail (str(exc))

    return {"ok": True, "units": parse_units(result.stdout), "error": None}

def main() -> int:
    parser = argparse.ArgumentParser(description="Runned systemd-units")
    parser.add_argument("-t", "--type", default="service", choices=UNIT_TYPES)
    parser.add_argument("--json", action="store_true", help="Output in JSON")
    args = parser.parse_args()

    report = collect(args.type)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    elif not report["ok"]:
        print(f"[!] {report['error']}")
    else:
        for u in report["units"]:
            print(f"{u['unit']:<45} {u['sub']:<10} {u['description']}")
        print(f"\nTotal: {len(report['units'])}")
    return 0 if report["ok"] else 1

def run(unit_type: str = "service") -> None:
    report = collect(unit_type)
    if not report["ok"]:
        print(f"[!] {report['error']}")
        return
    for u in report["units"]:
        print(f"{u['unit']:<45} {u['sub']:<10} {u['description']}")
    print(f"\nTotal: {len(report['units'])}")

if __name__ == "__main__":
    raise SystemExit(main())
