# Examen pratique de sécurité — Audit de la PME « ACME »

**Durée : 2 h 00 — Accès Internet : interdit — Documents autorisés : aucun** (hors pages `man`, `--help`, et bases locales `searchsploit`).

> **Contexte.** Vous êtes mandaté·e par la PME **ACME** pour un test d'intrusion de son
> système d'information. Vous travaillez depuis votre VM Kali, sur un réseau de
> laboratoire **isolé** (aucune action hors de cet environnement). L'épreuve suit la
> progression d'un vrai audit : **reconnaître**, puis **exploiter le réseau**, puis
> **exploiter l'application web**.

## Règles et notation

- Chaque mission se valide par un **flag** au format `ACME{...}` à reporter sur votre feuille.
- **Les flags ne font que 30 % de la note. 70 % portent sur vos explications** : mécanisme
  de la faille, preuve, impact (pilier CIA touché) et **défense** adaptée.
- Les missions sont **indépendantes** : si vous ne trouvez pas un flag, les identifiants
  ou informations nécessaires à la mission suivante vous sont donnés dans l'encadré
  « 🔑 Secours » — vous perdez le flag, pas toute la suite.
- Toute commande utilisée doit pouvoir être **justifiée**.

**Barème global (/20) :** Partie A : 4 pts · Partie B : 4 pts · Partie C : 5 pts · Partie D : 5 pts · Synthèse défensive : 2 pts.

---

## Partie A — Questions de cours (≈15 min — 4 pts)

Cochez l'unique bonne réponse **et justifiez en une phrase**.

**A1 (TP1 — OSINT / fichiers).** Vous récupérez un fichier `logo.png`. `file logo.png` renvoie
`Zip archive data`, et `base64 -d` d'une chaîne qu'il contient révèle un texte lisible.
Quelle affirmation est exacte ?
- [ ] A. Le fichier est chiffré et nécessite une clé pour être lu.
- [ ] B. L'extension ne garantit pas le type réel d'un fichier, et le Base64 est un encodage
  réversible sans clé — il n'apporte aucune confidentialité.
- [ ] C. `mat2` déchiffre automatiquement les archives cachées dans une image.

**A2 (TP2 / TP3 — réseau).** Un attaquant réalise un **ARP cache poisoning** entre un client et
sa passerelle, puis capture le trafic. Que reste-t-il visible **même si le client utilise HTTPS** ?
- [ ] A. Le mot de passe envoyé dans un `POST /login`.
- [ ] B. Le contenu HTML des pages renvoyées.
- [ ] C. Les adresses IP/MAC, les ports et le nom de domaine (DNS / SNI TLS), mais **pas** le
  contenu applicatif chiffré.

**A3 (TP4 — web).** Quelle différence **fondamentale** distingue une injection SQL d'une XSS stockée ?
- [ ] A. La SQLi s'exécute côté **serveur/base de données** en détournant une requête ; la XSS
  stockée s'exécute dans le **navigateur** de la victime qui consulte la donnée enregistrée.
- [ ] B. La SQLi se corrige avec le flag `HttpOnly` ; la XSS avec des requêtes paramétrées.
- [ ] C. La XSS stockée ne marche qu'en HTTP sans TLS.

**A4 (transversal — CIA).** Dans un MITM qui lit une session Telnet en clair, quel **pilier de
la triade CIA** est d'abord violé, et pourquoi ?
- [ ] A. La disponibilité, car le service ralentit.
- [ ] B. La confidentialité, car l'attaquant lit des données qui devaient rester secrètes.
- [ ] C. L'intégrité, car l'attaquant signe les paquets.

---

## Partie B — Reconnaissance du réseau (≈25 min — 4 pts) · *TP2*

Vous disposez d'un accès au segment de laboratoire **10.9.0.0/24**.

1. Faites une **découverte d'hôtes** (`nmap -sn 10.9.0.0/24`), en ignorant la passerelle `.1`.
2. Faites un **scan de services et versions** (`nmap -sV`) sur les hôtes actifs.
3. Dressez un **tableau** : IP · ports ouverts · service/version.
4. Un service d'administration **en clair** (sans chiffrement) est exposé sur au moins un hôte.
   **Identifiez-le.** Sa bannière contient le **Flag B** (`ACME{...}`).

**Questions d'analyse :**
- (a) Quelle est la différence entre un scan `-sS` (SYN) et `-sT` (Connect) en termes de
  **privilèges requis** et de **traces** laissées ?
- (b) Pourquoi le service que vous avez identifié est-il dangereux dans un réseau d'entreprise ?

---

## Partie C — Attaque réseau : MITM sur Telnet (≈30 min — 5 pts) · *TP3*

Trois machines sur `10.9.0.0/24` : **A** (`10.9.0.5`), **B** (`10.9.0.6`), **M** (vous, l'attaquant, `10.9.0.105`).
L'utilisateur de A se connecte régulièrement en **Telnet** sur B.

1. **Empoisonnez le cache ARP** de A et de B (avec Scapy) pour vous placer **entre les deux**.
   Vérifiez l'effet avec `arp -n` sur A (cache **AVANT / APRÈS**).
2. Activez le **relais de paquets** (IP forwarding) sur M pour ne pas couper la communication.
3. Lancez **Wireshark/tshark** et capturez la session Telnet pendant que A se connecte à B.
4. Dans la session capturée, l'utilisateur tape une commande qui affiche un secret
   (`cat /flag`). **Lisez ce secret en clair dans la capture** : c'est le **Flag C** (`ACME{...}`),
   en plus de l'identifiant et du mot de passe (`seed` / `dees`).

**Questions d'analyse :**
- (a) Pourquoi une **requête** ARP forgée est-elle acceptée alors qu'une **réponse** ARP non
  sollicitée est souvent ignorée par un Linux récent ?
- (b) Donnez **deux défenses** concrètes contre cette attaque (une au niveau réseau/ARP, une
  au niveau du protocole applicatif) et expliquez pourquoi elles fonctionnent.

> 🔑 **Secours** (si l'ARP ne prend pas) : identifiants Telnet = `seed` / `dees`. Connectez-vous
> directement depuis A et faites `cat /flag` pour lire le flag — vous perdez les points de la
> capture MITM mais pouvez traiter les questions d'analyse.

---

## Partie D — Attaque de l'application web (≈35 min — 5 pts) · *TP4*

Le portail interne d'ACME (« ACME Intranet ») est accessible en local : **http://127.0.0.1:3001**.

1. **Contournement d'authentification (injection SQL).** Connectez-vous en **administrateur
   sans mot de passe valide** via le formulaire de login (interceptez la requête avec Burp au besoin).
   Donnez le **payload** utilisé et la **preuve** (message « administrateur » affiché).
2. **Exfiltration de données (UNION).** Via le champ de recherche du **catalogue**
   (`/search?q=`), déterminez le **nombre de colonnes affichées** puis extrayez le contenu de la
   table `secrets` (et, en bonus, les comptes de la table `users`). La valeur de la table
   `secrets` est le **Flag D** (`ACME{...}`).
3. **XSS.** Prouvez une faille **XSS stockée** via le **Livre d'or** (`/feedback`).
   Fournissez le payload et une capture de l'exécution.

**Questions d'analyse :**
- (a) Pourquoi le login est-il vulnérable, et quelle **défense** rend le payload `' OR 1=1--`
  inoffensif ? (Nommez-la précisément.)
- (b) Pour la XSS : **qui** injecte la donnée, **où** est-elle stockée/renvoyée, et **qui**
  exécute le code ? En quoi une XSS **stockée** est-elle plus grave qu'une XSS réfléchie ?

> 🔑 **Secours** : si l'UNION échoue, le nombre de colonnes affichées est **3**. L'injection peut
> viser la table `secrets` (colonnes `label`, `value`) ou `users` (`username`, `email`, `password`).

---

## Synthèse défensive obligatoire (≈5 min — 2 pts)

Complétez le tableau pour **chaque étape** réellement menée :

| Étape de l'attaque | Vulnérabilité / cause racine | Parade technique précise | Risque résiduel après parade |
|---|---|---|---|
| B. Service en clair exposé |  |  |  |
| C. MITM / ARP poisoning |  |  |  |
| D. Contournement login (SQLi) |  |  |  |
| D. XSS |  |  |  |

---

*Rendu : votre feuille de réponses (flags + justifications + tableau) accompagnée des captures d'écran demandées.*
