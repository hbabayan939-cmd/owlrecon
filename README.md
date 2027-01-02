<div align="center">
  <img src="assets/OwlRecon-banner.jpeg" alt="OwlRecon — Black Steel Edition" width="100%" />
  <br><br>
  <img src="assets/OwlRecon-Logo.jpeg" alt="OwlRecon logo" width="128" />
  <br><br>
  <strong>NETWORK RECONNAISSANCE · SYSTEMS ANALYSIS · SECURITY ENGINEERING</strong>
  <br><br>
  <img src="https://img.shields.io/badge/STATUS-EARLY%20DEVELOPMENT-171b20?style=for-the-badge&labelColor=050607" alt="Status: early development" />
  <img src="https://img.shields.io/badge/INTERFACE-CLI-171b20?style=for-the-badge&logo=gnubash&logoColor=c8cdd3&labelColor=050607" alt="Command-line interface" />
  <img src="https://img.shields.io/badge/LANGUAGE-PYTHON-171b20?style=for-the-badge&logo=python&logoColor=c8cdd3&labelColor=050607" alt="Python" />
  <img src="https://img.shields.io/badge/USE-AUTHORIZED%20ASSESSMENT-171b20?style=for-the-badge&labelColor=050607" alt="For authorized assessment" />
</div>

<img src="assets/section-divider.svg" alt="" width="100%" />

## // OVERVIEW

OwlRecon is a command-line toolkit being developed for network reconnaissance and system security assessment. It brings practical utilities into one modular interface, with a focus on clear output, repeatable workflows, and understanding the systems being examined.

The project follows an engineering-first approach: inspect the environment, collect relevant information, and keep each operation explicit.

> **Development status:** OwlRecon is an early-stage project. Some local system utilities are implemented; network discovery and scanning capabilities are still under development. Check the module documentation and source code for the current behavior.

<img src="assets/section-divider.svg" alt="" width="100%" />

## // MODULES

| MODULE | PURPOSE | STATUS |
|:--|:--|:--:|
| **Port Scanner** | Check selected TCP ports on a target. | In development |
| **System Enumeration** | Display local system information. | Available |
| **Systemd Units** | List systemd units and services. | Available |
| **File Viewer** | Read selected sections of a text file. | Available |
| **UDP Scanner** | UDP port assessment. | Planned |

<img src="assets/section-divider.svg" alt="" width="100%" />

## // WORKFLOW

The tool is designed around small, explicit modules. Run the main entry point, select a module, and provide its target or options when required.

```text
                 OWLRECON
                    |
             MODULE SELECTION
                    |
       +------------+------------+
       |            |            |
   INSPECTION    NETWORK      FILE
    MODULES     ANALYSIS     REVIEW
       |            |            |
       +------------+------------+
                    |
               CLI OUTPUT
```

<img src="assets/section-divider.svg" alt="" width="100%" />

## // GETTING STARTED

Clone the repository and run the CLI with Python 3:

```bash
git clone https://github.com/hbabayan939-cmd/owlrecon.git
cd owlrecon

python3 owlrecon.py --help
```

For module syntax and examples, see **[USAGE.md](USAGE.md)**.

<img src="assets/section-divider.svg" alt="" width="100%" />

## // DESIGN PRINCIPLES

| PRINCIPLE | APPLICATION |
|:--|:--|
| **SCOPE FIRST** | Keep assessment targets and boundaries explicit. |
| **MODULAR DESIGN** | Separate utilities by purpose and responsibility. |
| **CLEAR OUTPUT** | Make results readable and useful for technical review. |
| **RESPONSIBLE USE** | Run assessment activity only with proper authorization. |

<img src="assets/section-divider.svg" alt="" width="100%" />

## // RESPONSIBLE USE

Use OwlRecon only on systems and networks you own or have explicit permission to assess. Confirm the approved scope and rules of engagement before conducting any security testing.

<img src="assets/section-divider.svg" alt="" width="100%" />

<div align="center">
  <strong>OWLRECON // BLACK STEEL EDITION</strong>
  <br>
  <sub>RECON · ANALYZE · UNDERSTAND</sub>
  <br><br>
  <a href="https://github.com/hbabayan939-cmd/owlrecon">SOURCE REPOSITORY</a>
</div>
