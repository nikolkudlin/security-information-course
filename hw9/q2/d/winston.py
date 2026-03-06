import socket
from scapy.all import *

SRC_PORT = 65000
message = "I love you"

def send_message(ip: str, port: int):
    """Send a *hidden* message to the given ip + port.

    Julia expects the message to be hidden in the TCP metadata, so re-implement
    this function accordingly.

    Notes:
    1. Use `SRC_PORT` as part of your implementation.
    """
    bits = ''.join(format(ord(i), '08b') for i in message) # bits representation. Reference: https://www.geeksforgeeks.org/python/python-convert-string-to-binary/
    pad_len = -len(bits) % 3
    bits += pad_len * '0'
    total_packets_num = int(len(bits) / 3)
    
    for i in range(total_packets_num):
        triplet = int(bits[3*i:3*i+3])
        packet = IP(dst=ip)/TCP(sport=SRC_PORT, dport=port, seq=i, ack=total_packets_num, reserved=triplet, flags='SA')
        send(packet)


def main():
    # WARNING: DO NOT MODIFY THIS FUNCTION!
    send_message('127.0.0.1', 1984)


if __name__ == '__main__':
    main() 
