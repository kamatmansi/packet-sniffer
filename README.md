# 🔍 Python Packet Sniffer

A lightweight network packet sniffer built with Python and Scapy that captures and analyzes TCP, UDP, and ICMP traffic in real time.

## Features
- Captures live network packets on a specified interface
- Displays source/destination IPs and ports with timestamps
- Supports BPF filters (e.g., only HTTP/HTTPS traffic)
- Logs captured packets to a file

## Technologies Used
- Python 3
- Scapy
- macOS / Linux

## How to Run
1. Install dependencies: `pip3 install scapy`
2. Run with sudo: `sudo python3 sniffer.py`
3. Change `interface` in `main()` to match your network interface (`ifconfig` to check)

## What I Learned
- How TCP/IP packets are structured
- How network interfaces work at the OS level
- BPF filter syntax used in tools like Wireshark and tcpdump
- Why tools like this require root privileges

## Disclaimer
This tool is for educational purposes only. Only capture traffic on networks you own or have permission to monitor.

