# Simple guide how to use OwlRecon

OwlRecon CLI-based network intelligence and security auditing toolkit for network reconnaissance, host discovery, port scanning, service enumeration, infrastructure mapping, and security assessment.
This project is still uder development and cannot yet compete with other similar projects, but there are already modules available for use.

## How ti use OwlRecon

OwlRecon is works buy calling the main file `owlrecon.py`, along with module name, target, and any flags if they exist.
Example

### Option A

```bash 
python3 owlrecon.py <module_name> <target>
```

### Option B (with flags)

```bash
python3 owlrecon.py <module_name> <target> <flag>
```

OwlRecon has only 4 modules to use, but in furute they will be more than 4

1. Port Scanner (command name: port_scan)
2. System Enumeration (command name: sys_enum)
3. Systemd Units List (command name: unit_list)
4. File viewer (command name: file_viewer)
