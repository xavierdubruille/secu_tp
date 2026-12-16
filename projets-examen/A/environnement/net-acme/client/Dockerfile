FROM ubuntu:22.04
# Client (hôte A) : se connecte en boucle à la victime en Telnet et affiche le flag,
# générant du trafic EN CLAIR que l'attaquant capturera après l'ARP poisoning.
RUN apt-get update && \
    apt-get install -y --no-install-recommends telnet expect iproute2 && \
    rm -rf /var/lib/apt/lists/*
COPY loop.exp /loop.exp
RUN chmod +x /loop.exp
CMD ["/loop.exp"]
