import scapy.all as S
import urllib.parse as urlparse
from typing import Tuple


WEBSITE = 'infosec.cs.tau.ac.il'


def parse_packet(packet) -> Tuple[str]:
    """
    If the given packet is a login request to the course website, return the
    username and password as a tuple => ('123456789', 'opensesame'). Otherwise,
    return None.

    Notes:
    1. You can assume the entire HTTP request fits within one packet, and that
       both the username and password are non-empty for login requests (if any
       of the above assumptions fails, it's OK if you don't extract the
       user/password - but you must still NOT crash).
    2. Filter the course website using the `WEBSITE` constant from above. DO NOT
       use the server IP for the filtering (as our domain may point to different
       IPs later and your code should be reliable).
    3. Make sure you return a tuple, not a list.
    """
    raw = packet.getlayer(S.Raw) # https://thepacketgeek.com/scapy/building-network-tools/part-04/
    if raw == None:
        return
    payload_lines = raw.load.decode().split('\r\n')

    for line in payload_lines: # Checks if host is course website
        if line.startswith("Host: "):
            if line.find(WEBSITE) < 0:
                return
    
    try: 
        d = urlparse.parse_qs(payload_lines[-1]) # Last line contains desired values (if login request)
        if "username" in d and "password" in d:
                return d["username"][0], d["password"][0] 
    except:
        return


def packet_filter(packet) -> bool:
    """
    Filter to keep only HTTP traffic (port 80) from any HTTP client to any
    HTTP server (not just the course website). This function should return
    `True` for packets that match the above rule, and `False` for all other
    packets.

    Notes:
    1. We are only keeping HTTP, while dropping HTTPS
    2. Traffic from the server back to the client should not be kept
    """
    
    """
    reference:
    https://0xbharath.github.io/art-of-packet-crafting-with-scapy/scapy/inspecting_packets/index.html
    """
    if packet.haslayer(S.TCP): # TCP packet
        if packet[S.TCP].dport == 80:  # http from client to server
            return True
    return False
    raise NotImplementedError()


def main(args):
    # WARNING: DO NOT EDIT THIS FUNCTION!
    if '--help' in args:
        print('Usage: %s [<path/to/recording.pcapng>]' % args[0])

    elif len(args) < 2:
        # Sniff packets and apply our logic.
        S.sniff(lfilter=packet_filter, prn=parse_packet)

    else:
        # Else read the packets from a file and apply the same logic.
        for packet in S.rdpcap(args[1]):
            if packet_filter(packet):
                print(parse_packet(packet))


if __name__ == '__main__':
    import sys
    main(sys.argv)
