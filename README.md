<div align="center">

<img src="assets/OwlRecon-banner.jpeg" alt="OwlRecon banner" width="100%" />

<br>

<img src="assets/OwlRecon-Logo.jpeg" alt="OwlRecon logo" width="116" />

# OWLRECON

**FIELD TOOLS FOR SYSTEM & NETWORK RECONNAISSANCE**

<sub>INSPECT · ENUMERATE · VERIFY</sub>

<br>

![Python](https://img.shields.io/badge/PYTHON-3.x-202326?style=flat-square&logo=python&logoColor=e0e0e0)
![Interface](https://img.shields.io/badge/INTERFACE-CLI-202326?style=flat-square&logo=gnubash&logoColor=e0e0e0)
![Stage](https://img.shields.io/badge/PROJECT-EARLY_STAGE-202326?style=flat-square)
![License](https://img.shields.io/badge/USE-AUTHORIZED_ONLY-8a5b32?style=flat-square)

</div>

<img src="assets/section-divider.svg" alt="" width="100%" />

## 01 / PROJECT BRIEF

OwlRecon is a modular command-line project for practical system inspection and basic network reconnaissance. It brings small utilities together behind one Python entry point.

The goal is straightforward: keep reconnaissance tasks accessible, make each module easy to understand, and build the toolkit incrementally.

> **Current state:** the project is under active development. The modules below describe the functionality currently present in the repository; behavior and coverage may change as the project evolves.

<img src="assets/section-divider.svg" alt="" width="100%" />

## 02 / TOOL INVENTORY

| TOOL | FUNCTION | STATE |
|:--|:--|:--:|
| `port_scan` | Basic TCP port checks against a specified host. | Available |
| `sys_enum` | Local host, kernel, architecture and memory information. | Available |
| `unit_list` | Displays systemd unit information. | Available |
| `file_viewer` | Reads the first or second 250-line section of a text file. | Available |
| UDP scanner | UDP port assessment. | Planned |

<img src="assets/section-divider.svg" alt="" width="100%" />

## 03 / EXECUTION MODEL

All modules are launched through the same entry point:

```text
                         owlrecon.py
                              |
                       MODULE ARGUMENT
                              |
              +---------------+---------------+
              |               |               |
          NETWORK          SYSTEM           FILE
          port_scan        sys_enum       file_viewer
                           unit_list
              |               |               |
              +---------------+---------------+
                              |
                          CLI OUTPUT
```

This keeps the interface small while allowing individual tools to remain separate Python modules.

<img src="assets/section-divider.svg" alt="" width="100%" />

## 04 / INSTALLATION

**Requirements:** Python 3.

```bash
git clone https://github.com/hbabayan939-cmd/owlrecon.git
cd owlrecon
python3 owlrecon.py --help
```

No package installation step is currently required for the modules exposed by the main CLI.

<img src="assets/section-divider.svg" alt="" width="100%" />

## 05 / QUICK COMMAND REFERENCE

**Inspect the local system**

```bash
python3 owlrecon.py sys_enum
```

**List systemd units**

```bash
python3 owlrecon.py unit_list
```

**Check selected TCP ports**

```bash
python3 owlrecon.py port_scan 127.0.0.1 22,80,443
```

**Read a file section**

```bash
python3 owlrecon.py file_viewer ./example.txt --top
python3 owlrecon.py file_viewer ./example.txt --bottom
```

For the full command guide, see **[USAGE.md](USAGE.md)**. Planned work is tracked in **[ROADMAP.md](ROADMAP.md)**.

<img src="assets/section-divider.svg" alt="" width="100%" />

## 06 / ENGINEERING NOTES

- **Modular by design** — each tool has a separate module.
- **Explicit execution** — modules are selected from the command line.
- **Readable output** — results are printed directly in the terminal.
- **Incremental development** — new capabilities are added as focused components.

<img src="assets/section-divider.svg" alt="" width="100%" />

## 07 / SCOPE & RESPONSIBILITY

Use OwlRecon only against systems you own or have explicit permission to assess. Keep testing within the agreed scope and follow the applicable rules of engagement.

<div align="center">

<img src="assets/section-divider.svg" alt="" width="100%" />

<sub>OWLRECON / FIELD MANUAL 001</sub>

**A SMALL TOOLKIT. A CLEAR SCOPE. A METHODICAL APPROACH.**

</div>
