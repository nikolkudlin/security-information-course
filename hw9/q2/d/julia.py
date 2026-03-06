import socket
from scapy.all import *

SRC_PORT = 65000
packets_received = dict()

def packet_check(packet):
    tcp = packet[TCP]
    seq = tcp.seq
    if seq not in packets_received:
        reserved = tcp.reserved
        triplet = format(reserved, '03b')
        packets_received[seq] = triplet
                
def port_filter(packet):
    if packet.haslayer(TCP):
        tcp = packet[TCP]
        if  tcp.sport == SRC_PORT and tcp.flags == 'SA' and tcp.seq <= tcp.ack:
            return True
    return False
       
def receive_message(port: int) -> str:
    """Receive *hidden* messages on the given TCP port.

    As Winston sends messages encoded over the TCP metadata, re-implement this
    function so to be able to receive the messages correctly.

    Notes:
    1. Use `SRC_PORT` as part of your implementation.
    """
    sniff(iface=get_if_list(), lfilter=port_filter, prn=packet_check, stop_filter=lambda x: x.haslayer(TCP) and x[TCP].ack == len(packets_received))
    
    sorted_keys = sorted(packets_received)
    bits = ''.join(packets_received[i] for i in sorted_keys)
    message = ''.join(chr(int(bits[i:i+8], 2)) for i in range(0, len(bits), 8)) # https://www.geeksforgeeks.org/python/convert-binary-to-string-using-python/
    return message

def main():
    # WARNING: DO NOT MODIFY THIS FUNCTION!
    message = receive_message(1984)
    print('received: %s' % message)


if __name__ == '__main__':
    main()
