import sys
import argparse
from modules import port_scan, sys_enum, unit_list, file_viewer, udp_scan

def main():
    parser = argparse.ArgumentParser(description="OwlRecon - Simple recon tool")
    parser.add_argument("module", choices=["port_scan", "sys_enum", "unit_list", "file_viewer", "udp_scan"])
    parser.add_argument("target", nargs="?")
    parser.add_argument("ports", nargs="?")
    parser.add_argument("--top", action="store_true")
    parser.add_argument("--bottom", action="store_true")
    args = parser.parse_args()

    if args.module == "port_scan":
        if not args.ports:
            print("Error: for port_scan need to select ports")
            sys.exit(1)
        port_scan.run(args.target, args.ports)
    elif args.module == "sys_enum":
        sys_enum.run()
    elif args.module == "unit_list":
        unit_list.run()
    elif args.module == "file_viewer":
        if not args.target:
            print("Error: file_viewer requires a file path")
            sys.exit(1)
        file_viewer.run(args.target, top=args.top, bottom=args.bottom)
    elif args.module == "udp_scan":
        if not args.target or not args.ports:
            print("Error: udp_scan requires target and ports")
            sys.exit(1)
        udp_scan.run(args.target, args.ports)

if __name__ == "__main__":
    main()
