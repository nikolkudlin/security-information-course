from scapy.all import *


def on_packet(packet):
    """Implement this to send a SYN ACK packet for every SYN.

    Notes:
    1. Use *ONLY* the `send` function from scapy to send the packet!
    """
    # None relevant cases: 
    
    # (1)
    if not packet.haslayer(TCP):
        return
        
    # (2)
    if packet[TCP].flags != 'S':
        return
   
   # Assemble the packet
    dst_ip = packet[IP].src
    src_ip = packet[IP].dst
    dst_port = packet[TCP].sport
    src_port = packet[TCP].dport
    ack = packet[TCP].seq + 1
    sa_packet = IP(dst=dst_ip, src=src_ip)/TCP(dport=dst_port, sport=src_port, ack=ack, flags='SA') 
    send(sa_packet)
    
def main(argv):
    # WARNING: DO NOT MODIFY THIS FUNCTION!
    sniff(prn=on_packet)


if __name__ == '__main__':
    # WARNING: DO NOT MODIFY THIS FUNCTION!
    import sys
    sys.exit(main(sys.argv))
