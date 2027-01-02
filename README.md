<div align="center">

<img src="assets/OwlRecon-banner.jpeg" alt="OwlRecon Black Steel banner" width="100%" />

<br><br>

<img src="assets/OwlRecon-Logo.jpeg" alt="OwlRecon Black Steel emblem" width="132" />

# OWLRECON

**RECONNAISSANCE / ENUMERATION / SYSTEM INTELLIGENCE**

<sub>BLACK STEEL EDITION &nbsp;·&nbsp; MODULAR PYTHON RECON TOOLKIT</sub>

<br>

![Python](https://img.shields.io/badge/PYTHON-3.x-17191c?style=for-the-badge&logo=python&logoColor=c4c8cc)
![CLI](https://img.shields.io/badge/INTERFACE-CLI-17191c?style=for-the-badge&logo=gnubash&logoColor=c4c8cc)
![Status](https://img.shields.io/badge/STATUS-IN_DEVELOPMENT-292d31?style=for-the-badge)
![Scope](https://img.shields.io/badge/SCOPE-AUTHORIZED_USE-292d31?style=for-the-badge)

</div>

<img src="assets/section-divider.svg" alt="" width="100%" />

## 01 — MISSION PROFILE

OwlRecon is a modular command-line toolkit for basic network reconnaissance and local system inspection. A single Python entry point dispatches focused modules, keeping the interface compact and the code easy to extend.

| DESIGNATION | DETAILS |
|:--|:--|
| **Platform** | Linux-oriented |
| **Runtime** | Python 3 |
| **Interface** | Command-line |
| **Architecture** | Separate modules, one entry point |
| **Development state** | Active / early stage |

> **Operational note:** features listed as available are present in the current codebase. Planned capabilities are clearly marked and are not represented as implemented.

<img src="assets/section-divider.svg" alt="" width="100%" />

## 02 — MODULE REGISTER

| MODULE | CAPABILITY | STATE |
|:--|:--|:--:|
| `port_scan` | Basic TCP connection checks against selected ports. | ONLINE |
| `sys_enum` | Local user, host, kernel, architecture, date and memory details. | ONLINE |
| `unit_list` | Lists systemd unit information. | ONLINE |
| `file_viewer` | Reads lines 1–250 or 251–500 from a text file. | ONLINE |
| UDP scanner | UDP port assessment. | PLANNED |

<img src="assets/section-divider.svg" alt="" width="100%" />

## 03 — CONTROL INTERFACE

Every module is called through the main script:

```text
                         OWLRECON.PY
                              |
                         MODULE SELECT
                              |
             +----------------+----------------+
             |                |                |
          NETWORK           SYSTEM            FILE
          port_scan         sys_enum       file_viewer
                            unit_list
             |                |                |
             +----------------+----------------+
                              |
                          CLI OUTPUT
```

The modules remain independent while sharing a consistent command interface.

<img src="assets/section-divider.svg" alt="" width="100%" />

## 04 — DEPLOYMENT

**Requirement:** Python 3.

```bash
git clone https://github.com/hbabayan939-cmd/owlrecon.git
cd owlrecon
python3 owlrecon.py --help
```

No additional package installation is currently required for the modules exposed by the main CLI.

<img src="assets/section-divider.svg" alt="" width="100%" />

## 05 — FIELD COMMANDS

**LOCAL SYSTEM ENUMERATION**
```bash
python3 owlrecon.py sys_enum
```

**SYSTEMD UNIT INVENTORY**
```bash
python3 owlrecon.py unit_list
```

**TCP PORT CHECK**
```bash
python3 owlrecon.py port_scan 127.0.0.1 22,80,443
```

**FILE SEGMENT VIEWER**
```bash
python3 owlrecon.py file_viewer ./example.txt --top
python3 owlrecon.py file_viewer ./example.txt --bottom
```

Full command details: **[USAGE.md](USAGE.md)**  
Planned development: **[ROADMAP.md](ROADMAP.md)**

<img src="assets/section-divider.svg" alt="" width="100%" />

## 06 — ENGINEERING PRINCIPLES

- **Modular structure** — each capability is isolated in its own module.
- **Direct execution** — select the required tool from the command line.
- **Transparent output** — results are returned directly to the terminal.
- **Incremental scope** — new capabilities are added as separate components.

<img src="assets/section-divider.svg" alt="" width="100%" />

## 07 — RULES OF ENGAGEMENT

Use OwlRecon only on systems you own or have explicit permission to assess. Keep all activity inside the agreed scope and follow the applicable rules of engagement.

<div align="center">

<img src="assets/section-divider.svg" alt="" width="100%" />

<sub>OWLRECON / BLACK STEEL EDITION</sub>

**DISCOVER WITH PRECISION. OPERATE WITHIN SCOPE.**

</div>
