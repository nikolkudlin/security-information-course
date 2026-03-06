import time
import os
from scapy.all import *


WINDOW = 60
MAX_ATTEMPTS = 15



ips = dict() # {ip: [counter, time of first SYN interaction]}
blocked = set()  # We keep blocked IPs in this set


def on_packet(packet):
    """This function will be called for each packet.

    Use this function to analyze how many packets were sent from the sender
    during the last window, and if needed, call the 'block(ip)' function to
    block the sender.

    Notes:
    1. You must call block(ip) to do the blocking.
    2. The number of SYN packets is checked in a sliding window.
    3. Your implementation should be able to efficiently handle multiple IPs.
    """
    # None relevant cases: 
    
    # (1)
    if not packet.haslayer(TCP):
        return
        
    # (2)
    ip = packet[IP].src
    if is_blocked(ip):
        return
        
    # (3)
    if packet[TCP].flags != 'S':
        return
    
    now = time.time()
    if ip in ips:
        if now - ips[ip][1] > WINDOW:
            ips[ip] = [1, now] # Restart
            
        else:
            ips[ip][0] += 1
            if ips[ip][0] > MAX_ATTEMPTS:
                ips.pop(ip)
                block(ip)  
    else:
        ips[ip] = [1, now]
        
def generate_block_command(ip: str) -> str:
    """Generate a command that when executed in the shell, blocks this IP.

    The blocking will be based on `iptables` and must drop all incoming traffic
    from the specified IP."""
    return f'iptables -A INPUT -s {ip} -j DROP'
    raise NotImplementedError()


def block(ip):
    # WARNING: DO NOT MODIFY THIS FUNCTION!
    os.system(generate_block_command(ip))
    blocked.add(ip)


def is_blocked(ip):
    # WARNING: DO NOT MODIFY THIS FUNCTION!
    return ip in blocked


def main():
    # WARNING: DO NOT MODIFY THIS FUNCTION!
    sniff(prn=on_packet)


if __name__ == '__main__':
    main()
