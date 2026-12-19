import argparse
import sys

from modules import port_scan

def main():
    parser = argparse.ArgumentParser(description="OwlRecon - Simple recon tool")
    parser.add_argument("module", choices=["port_scan", "sys-enum"])
    parser.add_argument("target")
    parser.add_argument("ports", nargs="?")
    args = parser.parse_args()

    if args.module == "port_scan":
        if not args.ports:
            print("Error: for port_scan need to select ports")
            sys.exit(1)
        port_scan.run(args.target, args.ports)
    elif args.module == "sys_enum":
        print("sys_enum not realised")

if __name__ == "__main__":
    main()
