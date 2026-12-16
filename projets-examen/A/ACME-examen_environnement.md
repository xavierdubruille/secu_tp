# Dossier technique de la VM d'examen « ACME » (hors-ligne, 2 h)

> Conformément à la consigne, le travail **commence par** (1) la liste des images Docker et
> programmes installés dans la VM d'examen, puis (2) la liste des destinations autorisées à
> traverser le pare-feu (tout le reste étant bloqué par défaut).

---

## 1. Images Docker et programmes installés dans la VM

### 1.1 Images Docker préchargées (hors-ligne)

Environnement **maison**, *inspiré* des labos SEED (TP3) et Juice Shop (TP4) mais sans en
réutiliser les images, construit à partir des sources fournies
dans `environnement/` (`docker compose up -d --build`). Images de base : `python:3.11-alpine`,
`python:3.11-slim`, `ubuntu:22.04`.

| Conteneur (construit) | IP (réseau `acme-net` 10.9.0.0/24) | Rôle | TP de référence |
|---|---|---|---|
| `acme-web` | 10.9.0.10 → **`127.0.0.1:3001`** | Portail web vulnérable maison (SQLi, UNION, XSS) | TP4 |
| `acme-client` (A) | 10.9.0.5 | Se connecte en boucle à B en Telnet (trafic en clair) | TP3 |
| `acme-victim` (B) | 10.9.0.6 | Serveur Telnet (`seed`/`dees`, flag dans `/home/seed/flag.txt`) | TP2, TP3 |
| `acme-attacker` (M) | 10.9.0.105 | Poste de l'étudiant : Scapy + tcpdump | TP3 |

> Les **images de base** doivent être tirées à l'avance (Internet dispo), puis
> `docker compose build` pré-construit tout. L'examen se déroule ensuite **réseau coupé**.
> Le détail des solutions est remis séparément à l'enseignant.

### 1.2 Programmes / outils installés sur la VM Kali

| Catégorie | Paquets / outils | Sert à |
|---|---|---|
| Orchestration | `docker.io`, `docker-compose` | Lancer les labos |
| Reconnaissance | `nmap` (+ scripts NSE) | Partie B (scan de services/versions) |
| Réseau / MITM | `python3-scapy`, `wireshark` / `tshark`, `net-tools` (`arp`), `iproute2` (`ip`), client `telnet` | Partie C (ARP poisoning + capture) |
| Audit web | navigateur (Firefox-ESR / Chromium), `burpsuite` (Community + navigateur intégré), `curl` | Partie D (SQLi / UNION / XSS) |
| OSINT / fichiers (QCM) | `file`, `coreutils` (`base64`, `strings`), `exiftool`, `binwalk`, `unzip`, `zbar-tools` (`zbarimg`), `mat2` | Partie A (questions TP1) |
| Recherche hors-ligne | `exploitdb` (`searchsploit`), pages `man` / `--help` | Documentation autorisée sans Internet |

---

## 2. Sites / destinations autorisés à travers le pare-feu

**Politique : *Deny by Default*** — tout le trafic sortant et routé est bloqué, SAUF :

| Destination autorisée | Protocole / port | Justification |
|---|---|---|
| `127.0.0.1` (loopback) | tous | Outils locaux + portail web ACME (`127.0.0.1:3001`) |
| `http://127.0.0.1:3001` | TCP 3001 | Accès au portail web vulnérable local | 
| `10.9.0.0/24` | tous (TCP/UDP/ICMP) | Réseau de laboratoire (hôtes A/B/M : scan, ARP, Telnet) |
| Bridges Docker (`172.16.0.0/12`) | tous | Communication interne des conteneurs |
| Serveur DHCP de l'hyperviseur (VMware NAT) | UDP 67/68 | Garder l'IP de la VM pendant l'épreuve (sinon le bail expire et la VM perd le réseau) |
| **Tout le reste (`0.0.0.0/0`)** | **tous** | **BLOQUÉ** — aucun accès Internet ; pas d'outils en ligne (jwt.io, crt.sh, gtfobins, nvd.nist.gov…) |

> **Décision de conception :** l'examen étant 100 % local, **aucun site Internet public n'est
> autorisé**. Les CVE/payloads éventuels se cherchent via `searchsploit` et les pages `man`.

### Règles iptables correspondantes

```bash
sudo iptables -A OUTPUT -o lo -j ACCEPT                 # loopback (portail web local)
sudo iptables -A OUTPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT  # réponses aux connexions entrantes (SSH…)
sudo iptables -A OUTPUT -p udp --sport 68 --dport 67 -j ACCEPT  # renouvellement DHCP de la VM
sudo iptables -A OUTPUT -d 10.9.0.0/24 -j ACCEPT        # réseau de labo
sudo iptables -A OUTPUT -d 172.16.0.0/12 -j ACCEPT      # bridges Docker
sudo iptables -P OUTPUT DROP                            # tout le reste : bloqué
sudo iptables -P FORWARD DROP
```

> ⚠️ La Partie C (MITM) nécessite le **relais** sur l'attaquant M :
> `sudo sysctl net.ipv4.ip_forward=1` (interne au labo, non concerné par le blocage sortant).

---

## 3. Lancement des labos le jour J

```bash
cd environnement
docker compose up -d --build     # construit et démarre web + client + victim + attacker
```

## 4. Placement des flags

- **Flag B (recon)** — bannière Telnet, visible sans login :
  ```bash
  docker exec acme-victim sh -c 'echo "ACME{...}" > /etc/issue.net'
  ```
- **Flag C (MITM)** — déjà présent dans l'image victime (`/home/seed/flag.txt`) et affiché en
  clair par le client A pendant sa session : `ACME{...}`.
- **Flag D (web)** — dans la table `secrets` du portail, extrait par UNION :
  `ACME{...}`. (Preuve login admin : `ACME{...}`.)

> Changez les valeurs des flags à chaque session pour éviter les fuites entre étudiants.

## 5. Check-list avant lancement

- [ ] `nmap -sV 10.9.0.0/24` montre le port **23** ouvert → Partie B jouable.
- [ ] La bannière Telnet affiche le **Flag B**.
- [ ] Le client A génère bien du trafic Telnet (le flag circule) → **Flag C** capturable.
- [ ] `http://127.0.0.1:3001` répond → Partie D jouable.
- [ ] L'injection UNION du portail renvoie le **Flag D**.
- [ ] `ping 8.8.8.8` échoue → hors-ligne confirmé.
