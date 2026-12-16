FROM python:3.11-slim
# Attaquant : Scapy + outils réseau pour l'ARP poisoning et la capture.
RUN apt-get update && \
    apt-get install -y --no-install-recommends tcpdump iproute2 net-tools iputils-ping telnet nmap procps && \
    rm -rf /var/lib/apt/lists/* && \
    pip install --no-cache-dir scapy
CMD ["sleep", "infinity"]
