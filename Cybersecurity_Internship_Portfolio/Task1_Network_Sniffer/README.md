# Task 1 — Basic Network Sniffer

A beginner Python network packet sniffer built with Scapy for the CodeAlpha cybersecurity task.

## Features

- Captures IPv4 packets visible to the selected network interface.
- Displays source and destination IP addresses.
- Identifies TCP, UDP, ICMP, and other IPv4 protocol traffic.
- Displays source and destination ports for TCP and UDP packets.
- Shows a limited hexadecimal payload preview when a packet contains a raw payload.
- Counts captured packets and reports protocol totals and percentages.
- Uses a 60-second capture timeout and `store=False`.

## Requirements

- Python 3
- Scapy
- Packet-capture permissions on the operating system

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install scapy
```

## Run

From this folder, run:

```bash
sudo .venv/bin/python network_sniffer.py
```

On macOS, packet capture may require administrator privileges. Enter your Mac login password only into the local Terminal prompt; never share it.

## Safety and privacy

Use this program only on your own device or on a network for which you have explicit permission to inspect traffic. The original version displays up to 32 bytes of payload in hexadecimal; payload data can contain sensitive information, so avoid capturing or sharing traffic unnecessarily. The hardened version in Task 3 disables payload previews by default and narrows the capture filter.

## Test evidence

A successful packet-capture test was observed during development. Keep the original terminal screenshot privately for assessment evidence, or redact local account names, device names, and network details before placing it in a public repository.
