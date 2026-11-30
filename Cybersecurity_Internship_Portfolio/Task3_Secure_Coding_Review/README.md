# Task 3 — Secure Coding Review

This folder contains the original Scapy-based network sniffer, a security-hardened educational revision, and the supporting audit documentation for the CodeAlpha secure-coding review task.

## Files

- `network_sniffer.py` — original application reviewed.
- `network_sniffer_secure.py` — revised version with validated target-IP filtering, payload previews disabled by default, and a limit on detailed packet output.
- `SECURITY_AUDIT_REPORT.md` — manual findings, recommendations, remediation status, and Bandit results.
- `BANDIT_SCAN_RESULTS.md` — concise scan-result summary transcribed from the terminal evidence screenshots.

## Tools

- Python 3
- Scapy
- Bandit 1.9.4

## Run the scanner

Create and activate a virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install scapy bandit
```

Run the revised sniffer:

```bash
sudo .venv/bin/python network_sniffer_secure.py
```

Enter an IPv4 address when prompted. The program captures traffic to or from that address for a limited period. Use it only on a device and network you own or are authorised to monitor.

## Run Bandit

```bash
bandit network_sniffer.py
bandit network_sniffer_secure.py
```

## Recorded static-analysis results

The terminal evidence screenshots show Bandit reporting **No issues identified** for both reviewed files: 101 lines in the original version and 118 lines in the revised version. See `BANDIT_SCAN_RESULTS.md`. Terminal screenshots were reviewed during preparation; keep them privately for assessment or redact local account and device details before publishing them.

A clean Bandit result does not prove that the program is secure. Static analysis only checks for issues covered by the tool's rules. The accompanying audit also documents manual security and privacy hardening observations, including capture scope, payload exposure, elevated privileges, and output volume.

## Safe use

Capture only traffic that you own or have explicit permission to inspect. Do not use this project to collect other people's private communications or credentials.
