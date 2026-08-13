# Engineering Journal - Week 01

## Objectives

- Establish professional engineering workspace.
- Deploy EVE-NG and provision Cisco, Palo Alto, and FortiGate images.
- Configure Git, GitHub SSH authentication, and Python virtual environments.

## Architecture

- Workstation: Windows 11 with WSL2 (Ubuntu)
- Hypervisor: Hyper-V running EVE-NG Community Edition
- Nodes: FortiGate-VM64-KVM, Cisco Images (L3-ADVENTERPRISEK9-M-15.4-2T.bin — IOS 15.4(2)T4, i86bi_linux-adventerprisek9-ms.156-3.M3a.bin — IOS 15.6(3)M3a, L2-ADVENTERPRISEK9-M-15.2-20150703.bin, i86bi_linux_l2-adventerprisek9-ms.SSA.high_iron_20180510.bin, and csr1000v-universalk9.16.12.05-serial.tgz)

## Problems Encountered

- Nested virtualization was not enabled by default for the EVE-NG VM under Hyper-V, so nodes inside EVE-NG failed to boot.
- docs/week01.md failed to save with a permission denied error, caused by creating the docs folder with sudo, which made it owned by root instead of my own user.

## Troubleshooting Steps

- Enabled nested virtualization via PowerShell: `Set-VMProcessor -VMName "EVE-NG" -ExposeVirtualizationExtensions $true`, then verified with `Get-VMProcessor`.
- Ran `/opt/unetlab/wrappers/unl_wrapper -a fixpermissions` after loading new device images to resolve EVE-NG permission issues.
- Caught the misplaced venv/data_formats files by checking `pwd` and `ls -la`, then moved them into the correct repo folder with `mv` before committing.
- Removed the root-owned docs folder with `sudo rmdir docs`, recreated it as a normal user with `mkdir docs`, which restored correct ownership and let VS Code save into it.

## Lessons Learned

- Always confirm `pwd` before creating new files — the wrong working directory silently orphans work outside the git repo.
- Never use `sudo` for everyday commands like `mkdir` inside your own home directory; it creates root-owned files that your own user can't write to later.
- Markdown needs a space after `#`/`-` and blank lines between blocks to render correctly — `cat` and the VS Code `Ctrl+Shift+V` preview are both fast ways to catch this before committing.
- JSON and YAML are just two syntaxes for the same structured data; Python's `json.load()` / `yaml.safe_load()` are what actually turn either one into something a script can use.

## Next Week's Goals

- Dive into Python functions, classes, and file handling.
- Write first Netmiko connection script to a Cisco router.