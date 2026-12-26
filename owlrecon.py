import sys
import argparse
from modules import port_scan, sys_enum, unit_list

def main():
    parser = argparse.ArgumentParser(description="OwlRecon - Simple recon tool")
    parser.add_argument("module", choices=["port_scan", "sys_enum", "unit_list"])
    parser.add_argument("target", nargs="?")
    parser.add_argument("ports", nargs="?")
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

if __name__ == "__main__":
    main()
