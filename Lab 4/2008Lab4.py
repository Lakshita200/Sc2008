# Importing Libraries
import pandas as pd
import matplotlib.pyplot as plt
from ipwhois import IPWhois
import networkx as nx
import pprint as pprint
#Import Data
column_names = ['Type', 
                'sflow_agent_address', 
                'inputPort', 'outputPort', 
                'src_MAC', 'dst_MAC', 
                'ethernet_type', 
                'in_vlan', 'out_vlan', 
                'src_IP', 'dst_IP', 
                'IP_protocol', 'ip_tos', 'ip_ttl',
                'src_transport_port', 'dst_transport_port', 
                'tcp_flags', 
                'packet_size', 'IP_size', 
                'sampling_rate',]
data = pd.read_csv(r'C:\Users\SWETA\Desktop\NTU\Data_2.csv', header = None, names = column_names)
#check data
data.head(10)
data.info()
# shape and null values
print("Shape of my data: " + str(data.shape))
print(data.isnull().sum())

# function to check organisation using IP address
def get_org(ip):
    ip_checker = IPWhois(ip)
    result = ip_checker.lookup_rdap()
    return result["asn_description"]

# Exercise 4A: Top 5 Talkers and Listeners

# Top 5 Talkers: IP addresses sending the most packets
talkers = data['src_IP'].value_counts().head(5)

print("\nTOP 5 TALKERS")
print("Rank | IP Address | Number of Packets | Organisation")

for rank, (ip, count) in enumerate(talkers.items(), start=1):
    try:
        organisation = get_org(ip)
    except Exception:
        organisation = "Organisation lookup failed"

    print(rank, "|", ip, "|", count, "|", organisation)


# Top 5 Listeners: IP addresses receiving the most packets
listeners = data['dst_IP'].value_counts().head(5)

print("\nTOP 5 LISTENERS")
print("Rank | IP Address | Number of Packets | Organisation")

for rank, (ip, count) in enumerate(listeners.items(), start=1):
    try:
        organisation = get_org(ip)
    except Exception:
        organisation = "Organisation lookup failed"

    print(rank, "|", ip, "|", count, "|", organisation)


# Exercise 4B: Transport Protocol

# Count the packet records for each IP protocol
protocol_counts = data['IP_protocol'].value_counts()

tcp_count = protocol_counts.get(6, 0)
udp_count = protocol_counts.get(17, 0)
other_count = len(data) - tcp_count - udp_count

total_packets = tcp_count + udp_count + other_count

print("\nEXERCISE 4B: TRANSPORT PROTOCOL")
print("Header Value | Protocol | Number of Packets | Percentage")

for protocol_number, name, count in [
    (6, "TCP", tcp_count),
    (17, "UDP", udp_count),
    ("Others", "Other IP protocols", other_count)
]:
    percentage = count / total_packets * 100
    print(f"{protocol_number} | {name} | {count} | {percentage:.2f}%")


# Exercise 4C: Application Protocol
import socket

# Find the top 5 destination ports from all records
top_ports = (
    data['dst_transport_port']
    .value_counts()
    .head(5)
)

print("\nEXERCISE 4C: TOP 5 APPLICATION PROTOCOLS")
print("Rank | Destination Port | Number of Packets | Service")

for rank, (port, count) in enumerate(top_ports.items(), start=1):

    # Find the most common transport protocol for this port
    port_data = data[
        data['dst_transport_port'] == port
    ]

    protocols = port_data['IP_protocol'].dropna()

    service_names = []

    # Check the service for each transport protocol found
    for protocol_number in protocols.unique():

        if protocol_number == 6:
            protocol = 'tcp'
        elif protocol_number == 17:
            protocol = 'udp'
        else:
            continue

        try:
            service = socket.getservbyport(int(port), protocol)
            if service not in service_names:
                service_names.append(service.upper())
        except OSError:
            continue

    if service_names:
        service = " / ".join(service_names)
    else:
        service = "Not found"

    print(f"{rank} | {port} | {count} | {service}")


# Exercise 4D: Total Traffic

# Estimate total traffic in bytes
total_traffic_bytes = (
    data['IP_size'] * data['sampling_rate']
).sum()

# Convert bytes to MB using decimal units
total_traffic_MB = total_traffic_bytes / 1_000_000

print("\nEXERCISE 4D: TOTAL TRAFFIC")
print(f"Estimated total traffic: {total_traffic_MB:.3f} MB")

# Exercise 4E: Top 5 Communication Pairs

communication_pairs = (
    data.groupby(['src_IP', 'dst_IP'])
    .size()
    .sort_values(ascending=False)
    .head(5)
)

print("\nEXERCISE 4E: TOP 5 COMMUNICATION PAIRS")
print("Rank | Source IP | Destination IP | Number of Packets")

for rank, ((src, dst), count) in enumerate(
    communication_pairs.items(), start=1
):
    print(f"{rank} | {src} | {dst} | {count}")

# Exercise 4E: Visualise Top 5 Communication Pairs in a Bar Chart

# Convert the source-destination pairs into readable labels
pair_labels = [
    f"{src} -> {dst}"
    for (src, dst), count in communication_pairs.items()
]

pair_counts = communication_pairs.values


# Horizontal bar chart (clearer for long IP addresses)


# Horizontal bar chart with packet counts at the end of each bar


# Exercise 4E: Top 5 Communication Pairs
# Number of sampled flow packets

plt.figure(figsize=(12, 6))

bars = plt.barh(pair_labels[::-1], list(pair_counts)[::-1])

# Add sampled packet counts at the end of each bar
for bar in bars:
    width = bar.get_width()
    plt.text(
        width + 20,
        bar.get_y() + bar.get_height() / 2,
        f'{int(width):,}',
        va='center'
    )

plt.title("Top 5 Communication Pairs")
plt.xlabel("Number of Sampled Flow Packets")
plt.ylabel("Source IP -> Destination IP")

plt.tight_layout()
plt.show()
