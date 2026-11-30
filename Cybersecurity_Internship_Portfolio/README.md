# CodeAlpha Cybersecurity Internship Projects

This repository contains three project deliverables prepared for the CodeAlpha cybersecurity internship tasks.

## Task 1 — Basic Network Sniffer

A Python and Scapy program that captures visible IPv4 packets, displays source and destination IP addresses, identifies common protocols, shows TCP/UDP ports, provides a limited hexadecimal payload preview, and summarises packet counts.

Folder: [`Task1_Network_Sniffer/`](Task1_Network_Sniffer/)

## Task 2 — Phishing Awareness Training

A 12-slide PowerPoint training presentation covering phishing basics, social-engineering tactics, suspicious emails, fake websites, safer practices, response and reporting, and a knowledge-check quiz.

Folder: [`Task2_Phishing_Awareness/`](Task2_Phishing_Awareness/)

## Task 3 — Secure Coding Review

A manual review and Bandit static-analysis exercise using the network sniffer as the application under review. The folder includes the original code, a hardened educational revision, scan-result documentation, evidence screenshots, and the security audit report.

Folder: [`Task3_Secure_Coding_Review/`](Task3_Secure_Coding_Review/)

## Tools and technologies

- Python 3
- Scapy
- Bandit
- PowerPoint
- Markdown documentation

## Important security and privacy note

The network-sniffer projects are educational. Only capture traffic on devices and networks you own or have explicit permission to monitor. Packet payloads may contain sensitive information. The revised version disables payload previews by default and narrows the capture filter, but it still may require elevated privileges depending on the operating system. A clean Bandit scan is not proof that software is completely secure.

## Project status

These folders organise the current deliverables and evidence for Tasks 1–3. Review each task README for setup, execution, scope, and limitations before presenting or submitting the work. Terminal screenshots are intentionally not bundled in this public-ready archive because they may reveal local device/account details; retain them privately or redact them before public upload.
