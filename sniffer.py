from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime
import logging                                                
logging.basicConfig(filename="capture.log", level=logging.INFO) 

def process_packet(packet):
    timestamp = datetime.now().strftime("%H:%M:%S")
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = ""
        if TCP in packet:
            protocol = "TCP"
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
            print(f"[{timestamp}] {protocol} | {src_ip}:{src_port} → {dst_ip}:{dst_port}")
            logging.info(f"[{timestamp}] {protocol} | {src_ip} → {dst_ip}")
        elif UDP in packet:
            protocol = "UDP"
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport
            print(f"[{timestamp}] {protocol} | {src_ip}:{src_port} → {dst_ip}:{dst_port}")
            logging.info(f"[{timestamp}] {protocol} | {src_ip} → {dst_ip}")
        elif ICMP in packet:
            protocol = "ICMP"
            print(f"[{timestamp}] {protocol} | {src_ip} → {dst_ip}")
            logging.info(f"[{timestamp}] {protocol} | {src_ip} → {dst_ip}")


def main():
    interface = "en0"
    print(f"[*] Starting packet capture on {interface}...")
    print(f"[*] Capturing packets. Press Ctrl+C to stop early.\n")
    sniff(iface=interface, prn=process_packet, filter="tcp port 80 or tcp port 443", store=False)
    print("\n[*] Capture complete.")

if __name__ == "__main__":
    main()
