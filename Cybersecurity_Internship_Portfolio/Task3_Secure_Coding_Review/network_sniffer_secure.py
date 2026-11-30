import ipaddress
from collections import Counter

from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw


# ==========================================
# SECURITY CONFIGURATION
# ==========================================

CAPTURE_DURATION = 60
MAX_DISPLAYED_PACKETS = 50

# Payload inspection is disabled by default.
SHOW_PAYLOAD_PREVIEW = False
PAYLOAD_PREVIEW_BYTES = 32

packet_count = 0

protocol_counts = Counter({
    "TCP": 0,
    "UDP": 0,
    "ICMP": 0,
    "Other": 0
})


# ==========================================
# PACKET ANALYSIS
# ==========================================

def analyze_packet(packet):

    global packet_count

    if not packet.haslayer(IP):
        return

    packet_count += 1

    ip_layer = packet[IP]

    source_ip = ip_layer.src
    destination_ip = ip_layer.dst

    if packet.haslayer(TCP):

        protocol = "TCP"
        ports = (
            f"{packet[TCP].sport} -> "
            f"{packet[TCP].dport}"
        )

    elif packet.haslayer(UDP):

        protocol = "UDP"
        ports = (
            f"{packet[UDP].sport} -> "
            f"{packet[UDP].dport}"
        )

    elif packet.haslayer(ICMP):

        protocol = "ICMP"
        ports = "Not applicable"

    else:

        protocol = "Other"
        ports = "Not applicable"

    protocol_counts[protocol] += 1

    # Limit detailed terminal output.
    if packet_count > MAX_DISPLAYED_PACKETS:

        if packet_count == MAX_DISPLAYED_PACKETS + 1:
            print("\nFurther packet details suppressed.")
            print("Packet counting continues.")

        return

    print("\n========================================")
    print("             PACKET CAPTURED")
    print("========================================")

    print("Packet Number  :", packet_count)
    print("Source IP      :", source_ip)
    print("Destination IP :", destination_ip)
    print("Protocol       :", protocol)
    print("Protocol Number:", ip_layer.proto)
    print("Ports          :", ports)

    # Display payload only when explicitly enabled.
    if SHOW_PAYLOAD_PREVIEW and packet.haslayer(Raw):

        payload = packet[Raw].load
        preview = payload[:PAYLOAD_PREVIEW_BYTES]

        print("Payload (hex):", preview.hex(" "))

    else:

        print("Payload Preview: Disabled for privacy")

    print("========================================")


# ==========================================
# STATISTICS
# ==========================================

def display_statistics():

    print("\n========================================")
    print("           PACKET STATISTICS")
    print("========================================")

    print("Total Packets Captured:", packet_count)

    for protocol in ["TCP", "UDP", "ICMP", "Other"]:

        count = protocol_counts[protocol]

        percentage = (
            count / packet_count * 100
            if packet_count else 0
        )

        print(
            f"{protocol:<10}: {count:<6} "
            f"({percentage:.2f}%)"
        )

    print("----------------------------------------")
    print("Total:", sum(protocol_counts.values()))
    print("========================================")


# ==========================================
# START SECURE SNIFFER
# ==========================================

def start_sniffer():

    print("\n========================================")
    print("       SECURE NETWORK SNIFFER")
    print("========================================")

    target_input = input(
        "Enter an IPv4 address to monitor: "
    ).strip()

    try:

        target_ip = str(ipaddress.IPv4Address(target_input))

    except ipaddress.AddressValueError:

        print("Invalid IPv4 address. Capture cancelled.")
        return

    capture_filter = f"host {target_ip}"

    print("\nMonitoring traffic to/from:", target_ip)
    print("Capture duration:", CAPTURE_DURATION, "seconds")
    print("Payload previews: Disabled")
    print("Promiscuous mode: OFF")
    print("Press Ctrl+C to stop early.")

    try:

        sniff(
            filter=capture_filter,
            prn=analyze_packet,
            store=False,
            timeout=CAPTURE_DURATION,
            promisc=False
        )

    except KeyboardInterrupt:

        print("\nCapture stopped by user.")

    except Exception as error:

        print("\nCapture error:", error)
        print("Check capture permissions and network interface.")
        return

    print("\nCAPTURE COMPLETED")

    display_statistics()

    print("\nThank you for using Secure Network Sniffer!")


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    start_sniffer()
