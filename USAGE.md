# OwlRecon / Usage Manual

OwlRecon is launched through `owlrecon.py`. Select a module first, then provide the arguments required by that module.

## Command structure

```bash
python3 owlrecon.py <module> [target] [ports] [options]
```

Available module names:

| Module | Required input |
|:--|:--|
| `port_scan` | Host and port list |
| `sys_enum` | None |
| `unit_list` | None |
| `file_viewer` | File path |

## 1. System enumeration

Collects local system information, including username, hostname, kernel release, architecture, date and memory information.

```bash
python3 owlrecon.py sys_enum
```

## 2. Systemd unit listing

Displays systemd unit information using the default unit type configured by the module.

```bash
python3 owlrecon.py unit_list
```

The module currently exposes the default service listing through the main OwlRecon CLI.

## 3. TCP port checks

Provide a hostname or IP address followed by a comma-separated list of ports. Port ranges are also accepted.

```bash
# Check individual ports
python3 owlrecon.py port_scan 127.0.0.1 22,80,443

# Check a port range
python3 owlrecon.py port_scan 127.0.0.1 1-100

# Combine ranges and individual ports
python3 owlrecon.py port_scan 127.0.0.1 22,80,8000-8010
```

This module performs basic TCP connection checks. It is not a full service/version detector.

## 4. File viewer

Reads a file in two fixed sections:

- `--top` — lines 1–250.
- `--bottom` — lines 251–500.

```bash
# Read the first section
python3 owlrecon.py file_viewer ./example.txt --top

# Read the second section
python3 owlrecon.py file_viewer ./example.txt --bottom
```

If the selected section extends beyond the end of the file, only the lines that exist are displayed.

## Notes

- Run commands from the repository directory.
- Use `python3 owlrecon.py --help` to inspect the main CLI arguments.
- Some modules depend on the host operating system and available system utilities.
- Only scan systems and networks you own or are explicitly authorized to assess.
