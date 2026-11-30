# Secure Coding Review — Basic Network Sniffer

**Project:** CodeAlpha Task 3 — Secure Coding Review  
**Application:** Basic Network Sniffer  
**Language:** Python  
**Packet library:** Scapy  
**Static analysis tool:** Bandit 1.9.4  
**Review date:** 30 November 2026

## 1. Objective and scope

This review examines the Python network-sniffer application for common secure-coding weaknesses. The review includes manual source inspection and Bandit static analysis of the original and security-hardened versions.

The application is intended for educational packet inspection on a device or network the operator is authorised to monitor. This review is not a penetration test, a full threat model, or a guarantee that the program is free of vulnerabilities.

## 2. Tools and methods

- **Manual code review:** Inspected packet filtering, payload handling, output volume, privilege requirements, input validation, and error handling.
- **Bandit:** Ran static analysis against both Python files.
- **Basic connectivity test:** Ran `ping -c 4 1.1.1.1`; the terminal screenshot showed four replies received and 0% packet loss.

## 3. Static analysis results

| File | Lines scanned | Bandit findings |
|---|---:|---:|
| `network_sniffer.py` (original) | 101 | 0 issues identified |
| `network_sniffer_secure.py` (hardened) | 118 | 0 issues identified |

For the hardened version, the screenshot showed zero findings at low, medium, and high severity, and zero findings at low, medium, and high confidence.

**Interpretation:** Bandit did not detect any issue covered by its enabled checks in either file. Static analysis has limits: it does not prove that the program is secure and may not detect privacy, configuration, operational, or logic problems.

## 4. Manual review findings

The following are security and privacy hardening observations from the source review. They are not confirmed exploits and were not reported by Bandit.

### Finding 1 — Broad capture scope

- **Original behaviour:** The original program used `filter="ip"`, capturing IPv4 packets visible on the selected interface.
- **Risk:** Capturing more traffic than needed can expose unrelated network metadata and increase privacy impact.
- **Recommendation:** Use an explicit, validated target and a narrow capture filter; capture only on a network/interface for which permission has been granted.
- **Hardened-version change:** The improved version validates an IPv4 address with Python's `ipaddress.IPv4Address` and uses a `host <validated-address>` capture filter.
- **Status:** Mitigated in the supplied hardened version, subject to correct operator configuration and authorisation.

### Finding 2 — Payload data displayed in the terminal

- **Original behaviour:** The original program printed up to 32 bytes of raw packet payload in hexadecimal.
- **Risk:** Payloads can contain sensitive information when traffic is not encrypted. Terminal output may be visible to other users or captured in logs/screenshots.
- **Recommendation:** Make payload inspection opt-in, minimise the amount displayed, and avoid storing or sharing payload data unnecessarily.
- **Hardened-version change:** Payload previews are disabled by default through `SHOW_PAYLOAD_PREVIEW = False`.
- **Status:** Mitigated by default; enabling the option reintroduces the exposure and should only be done when necessary and authorised.

### Finding 3 — Elevated process privileges

- **Original behaviour:** On the tested Mac, packet capture was launched using `sudo`, which runs the Python process with elevated privileges.
- **Risk:** If the application or one of its dependencies is compromised, the impact may be greater because the whole process has elevated privileges.
- **Recommendation:** Apply least privilege. Where practical, use a narrowly scoped capture helper or platform-supported capture permissions so the full application does not need to run as administrator. Run only trusted code and keep dependencies updated.
- **Hardened-version change:** No complete privilege-separation mechanism has been implemented. The operator still uses elevated privileges where the operating system requires them.
- **Status:** Open recommendation; not fully remediated.

### Finding 4 — Unbounded detailed terminal output

- **Original behaviour:** The original program printed details for every captured packet.
- **Risk:** A busy interface can generate very large amounts of output, making the program harder to use and potentially affecting responsiveness.
- **Recommendation:** Limit detailed packet output and continue to maintain aggregate counters.
- **Hardened-version change:** Detailed packet output is capped at 50 packets; packet counting and protocol statistics continue.
- **Status:** Mitigated for detailed terminal output. Total capture volume is still dependent on the traffic observed during the configured capture period.

## 5. Additional good practices observed

- `store=False` prevents Scapy from keeping the captured packet list in memory.
- `promisc=False` avoids requesting promiscuous-mode capture.
- A finite capture timeout is configured.
- The target IP input is validated before it is inserted into the BPF filter string.
- No hardcoded passwords, API keys, or other credentials were found in the reviewed source.
- Exceptions are caught and reported, although production software should also ensure errors do not disclose unnecessary sensitive information.

## 6. Recommendations for continued secure development

1. Capture only traffic that the operator is authorised to inspect.
2. Keep payload previews disabled unless there is a clear, approved need.
3. Minimise privileges and avoid running unrelated application logic as administrator.
4. Keep Scapy and other dependencies updated; use a virtual environment and review dependency sources.
5. Keep packet output limited and avoid retaining sensitive packet contents.
6. Test capture filters and protocol handling on the intended operating system and network interface.
7. Treat a clean static-analysis result as one piece of evidence, not as proof of security.

## 7. Conclusion

Bandit 1.9.4 reported **zero issues** for both the original and hardened Python files in the scans recorded for this review. Manual inspection identified privacy, privilege, and output-volume hardening opportunities. The hardened version narrows capture to a validated target IP, disables payload previews by default, and caps detailed output at 50 packets. Elevated privileges remain an operational concern and are documented as an open recommendation.

The application is suitable as an educational secure-coding review exercise after documenting these limitations. Further testing and review would be required before using it in a production environment.

## 8. Evidence to retain

Keep the following evidence with the project submission. Before publishing terminal screenshots in a public repository, redact local account names, device names, and any network details that should not be public:

- Original Bandit scan screenshot (`network_sniffer.py`: 101 lines, zero findings).
- Hardened Bandit scan screenshot (`network_sniffer_secure.py`: 118 lines, zero findings).
- Test screenshot showing the ping command received 4 replies with 0% packet loss.
- The reviewed source files: `network_sniffer.py` and `network_sniffer_secure.py`.
