from scapy.all import sniff


def packet_callback(packet):
    # Print the summary of the packet
    print(packet.summary())


sniff(prn=packet_callback, count=70) 
