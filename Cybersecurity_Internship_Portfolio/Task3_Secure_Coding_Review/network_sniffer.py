from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw

# ==========================================
# GLOBAL VARIABLES
# ==========================================

packet_count = 0

protocol_counts = {
    "TCP": 0,
    "UDP": 0,
    "ICMP": 0,
    "Other": 0
}


# ==========================================
# PACKET ANALYSIS FUNCTION
# ==========================================

def analyze_packet(packet):

    global packet_count, protocol_counts

    # Check whether packet contains IPv4
    if not packet.haslayer(IP):
        return

    packet_count += 1

    ip_layer = packet[IP]

    source_ip = ip_layer.src
    destination_ip = ip_layer.dst

    # Identify protocol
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

    # Update protocol statistics
    protocol_counts[protocol] += 1

    # Display packet information
    print("\n========================================")
    print("             PACKET CAPTURED")
    print("========================================")

    print("Packet Number  :", packet_count)
    print("Source IP      :", source_ip)
    print("Destination IP :", destination_ip)
    print("Protocol       :", protocol)
    print("Protocol Number:", ip_layer.proto)
    print("Ports          :", ports)

    # Display payload preview
    if packet.haslayer(Raw):

        payload = packet[Raw].load

        preview = payload[:32]

        print("Payload (hex)  :", preview.hex(" "))

        if len(payload) > 32:
            print("Payload note   : Preview limited to 32 bytes")

    else:

        print("Payload        : No raw payload detected")

    print("========================================")


# ==========================================
# PROTOCOL STATISTICS FUNCTION
# ==========================================

def display_statistics():

    print("\n========================================")
    print("           PACKET STATISTICS")
    print("========================================")

    print("Total Packets Captured:", packet_count)

    print("----------------------------------------")

    for protocol, count in protocol_counts.items():

        percentage = (
            (count / packet_count) * 100
            if packet_count > 0
            else 0
        )

        print(
            f"{protocol:<10}: {count:<6} "
            f"({percentage:.2f}%)"
        )

    print("----------------------------------------")
    print("Total:", sum(protocol_counts.values()))

    print("========================================")


# ==========================================
# START NETWORK SNIFFER
# ==========================================

def start_sniffer():

    print("\n========================================")
    print("          BASIC NETWORK SNIFFER")
    print("========================================")

    print("Capturing IPv4 packets for 60 seconds...")
    print("Promiscuous mode: OFF")
    print("Press Ctrl+C to stop early.")

    print("----------------------------------------")

    try:

        sniff(
            filter="ip",
            prn=analyze_packet,
            store=False,
            timeout=60,
            promisc=False
        )

    except KeyboardInterrupt:

        print("\nCapture stopped by user.")

    except Exception as error:

        print("\nCapture error:", error)
        print("Check permissions and Scapy installation.")

        return

    # Display final statistics
    print("\n========================================")
    print("           CAPTURE COMPLETED")
    print("========================================")

    display_statistics()

    print("\nThank you for using Network Sniffer!")


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    start_sniffer()
