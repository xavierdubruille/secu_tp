FROM ubuntu:22.04
# Victime : serveur Telnet EN CLAIR (volontairement) — labo isolé uniquement.
RUN apt-get update && \
    apt-get install -y --no-install-recommends inetutils-inetd inetutils-telnetd iproute2 && \
    rm -rf /var/lib/apt/lists/*
# Compte de démonstration seed / dees
RUN useradd -m -s /bin/bash seed && echo 'seed:dees' | chpasswd
# Le "secret" que l'utilisateur affichera pendant sa session (voyagera en clair)
RUN echo 'ACME{MITM_T3LN3T_EN_CL41R}' > /home/seed/flag.txt && chown seed:seed /home/seed/flag.txt
# Service telnet via inetd (binaires GNU inetutils)
RUN echo 'telnet stream tcp nowait root /usr/sbin/telnetd telnetd' > /etc/inetd.conf
EXPOSE 23
# -d : mode debug => reste au premier plan (le conteneur ne s'arrête pas)
CMD ["/usr/sbin/inetutils-inetd", "-d", "/etc/inetd.conf"]
