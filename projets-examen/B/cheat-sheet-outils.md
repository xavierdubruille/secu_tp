# Cheat sheet — la boîte à outils

**Examen pratique Sécurité des réseaux.** Document **autorisé pendant l'épreuve**.

> Cette fiche décrit **ce que fait chaque outil** et **comment on s'en sert**, avec des exemples
> **génériques** (remplacez `<cible>`, `fichier.ext`, `<ip>` par vos valeurs). Elle **ne contient
> aucune réponse** : à vous de reconnaître, à partir de l'indice du sujet, **quel** outil sortir et
> **comment lire** son résultat. Tout est installé dans la VM. Rien à mémoriser.

**Convention :** `<...>` = à remplacer. `#` = un commentaire. Une sortie « utile » = les 2-3 lignes
qui prouvent le constat, pas tout le flot.

---

## 1. Le navigateur et ses outils de développement

Ouvrez les outils de dev avec **`F12`** (ou clic droit → *Inspecter*).

| Onglet | Ce qu'on y fait |
|---|---|
| **Afficher la source** (`Ctrl+U` ou clic droit → *Afficher le code source*) | Lire le **HTML brut** : commentaires, liens, fichiers référencés, TODO oubliés. |
| **Elements / Inspecteur** | Voir le DOM rendu, les attributs. |
| **Application / Stockage** | Lire et **modifier** ce que le site garde côté client : **Local Storage**, **Session Storage**, cookies. |
| **Network / Réseau** | Voir chaque requête (URL, méthode, en-têtes, corps, réponse). |
| **Console** | Messages JS, erreurs. |

**Bon réflexe.** Beaucoup d'applis web modernes sont des *single-page apps* : les « pages » sont des
**routes** dans l'URL, souvent après un `#` (ex. `http://<cible>/#/<route>`). Une route non affichée
dans le menu reste **tapable à la main**. Et ce qu'une page garde en Storage est **éditable** — ce
qui n'en fait pas une donnée de confiance.

---

## 2. Analyse de fichiers

### `file` — quel est le *vrai* type d'un fichier
L'extension est une étiquette ; `file` lit les **octets de signature** et dit ce que le fichier est
vraiment.
```
file fichier.ext
file *                     # tout le dossier d'un coup
```

### `exiftool` — lire les métadonnées d'une image ou d'un document
Affiche les champs cachés : auteur, appareil, logiciel, dates, **GPS**, commentaires, mots-clés…
```
exiftool fichier.jpg
exiftool fichier.pdf
exiftool -gps:all -c '%.6f' photo.jpg     # coordonnées GPS en décimal
exiftool -Author -Creator -Keywords doc.pdf
```
*Lire une position GPS → une adresse :* reportez les coordonnées `lat, lon` sur une carte pour nommer
le lieu (quartier, rue). **Donner l'adresse, pas juste les chiffres.**

### `strings` — extraire le texte lisible d'un binaire
```
strings fichier.bin
strings -n 8 fichier.bin | less      # chaînes d'au moins 8 caractères
```

### `binwalk` / `unzip` — un fichier caché *dans* un autre
Un fichier peut en **contenir** un autre (p. ex. une archive greffée après une image).
```
binwalk fichier.png          # repère des signatures embarquées
binwalk -e fichier.png       # tente d'extraire ce qui est embarqué
unzip -l fichier.png         # liste un zip même "collé" derrière autre chose
unzip fichier.png -d sortie/ # extrait dans un dossier dédié
```

### `zip` — créer / inspecter une archive
```
zip archive.zip f1 f2        # créer
unzip -l archive.zip         # inspecter sans extraire
```

### `base64` — encoder / **décoder** (⚠ ce n'est PAS du chiffrement)
Une chaîne de lettres/chiffres avec `+ / =`, de longueur multiple de 4, « qui a l'air chiffrée », est
souvent du **base64** : réversible par **tout le monde**, aucune confidentialité.
```
echo 'VGV4dGU=' | base64 -d        # décoder
base64 -d fichier.txt              # décoder le contenu d'un fichier
echo -n 'Texte' | base64           # (encoder, pour comprendre le sens inverse)
```

### `zbarimg` — décoder un QR code / code-barres sans téléphone
```
zbarimg image.png
zbarimg --quiet image.png          # n'affiche que le contenu décodé
```

---

## 3. Réseau

### `nmap` — cartographier hôtes, ports et **versions**
Par défaut, `nmap` dit surtout « ouvert / fermé ». L'option **`-sV`** va plus loin : elle
**interroge** chaque service pour en **deviner le produit et la version**.
```
nmap <ip>                          # ports ouverts (TCP par défaut)
nmap -sV <ip1> <ip2>               # + produit/version des services
nmap -sV -p- <ip>                  # tous les ports TCP (lent)
nmap -sU <ip>                      # scan UDP (séparé : non fait par défaut !)
nmap --script <nom> <ip>           # scripts NSE
```
**À savoir (limites d'un scan par défaut) :** il **ne teste pas l'UDP**, ni les ports **hors** de sa
sélection par défaut. « Hôte vivant » **≠** « aucun port intéressant ». Et une adresse en `.1` est
souvent une **passerelle**, pas une cible.

### `smbclient` — partages de fichiers (SMB / Samba)
SMB = le partage de fichiers le plus répandu côté Windows/Samba. On peut tenter une connexion
**anonyme (invité)** : utilisateur vide, pas de mot de passe → `-U '%' -N`.
```
smbclient -L //<ip> -U '%' -N                  # lister les partages, en invité
smbclient //<ip>/<partage> -U '%' -N           # ouvrir un partage en invité
#   puis, dans l'invite smb:\>  :  ls   /   get <fichier>   /   more <fichier>
smbclient //<ip>/<partage> -U '%' -N -c 'ls; get <fichier> -'   # tout en une ligne
```
**Condition d'accès :** notez si le partage s'ouvre **en invité** ou **exige un compte**. Un **refus**
sur un partage protégé est **normal** (c'est le bon comportement), pas une panne.

### `snmpwalk` — interroger un service SNMP
```
snmpwalk -v2c -c public <ip>        # parcourt la MIB avec la communauté "public"
```

### `dig` / `whois` — DNS et enregistrement d'un domaine
```
dig <domaine>                       # A / AAAA
dig <domaine> MX                    # serveurs de mail
dig <domaine> TXT                   # SPF, etc.
whois <domaine>                     # titulaire, dates (via le whois autorisé pour .be)
```

---

## 4. Web (HTTP)

### `curl` — parler à un serveur web en ligne de commande
```
curl -sS http://<cible>/            # récupérer une page (silencieux mais montre les erreurs)
curl -sS -I http://<cible>/         # SEULEMENT les en-têtes de réponse (bannière, version)
curl -sS -i http://<cible>/         # en-têtes + corps
curl -sS -X POST -d '<corps>' http://<cible>/<chemin>     # envoyer une requête POST
curl -sS -H 'Content-Type: application/json' -d '{"k":"v"}' http://<cible>/<api>
```
**Lire une bannière :** `-I` suffit souvent à voir l'en-tête `Server:` (produit + version). Attention,
une bannière **peut être falsifiée** : elle *suggère*, elle ne *prouve* pas.

**`--path-as-is` — garder le chemin tel quel.** Par défaut, `curl` « nettoie » le chemin (il résout
les `..` et `.` avant d'envoyer). Pour tester un **chemin exactement** tel qu'on l'écrit, il faut le
lui interdire :
```
curl -sS --path-as-is 'http://<cible>/<chemin/avec/../des/../segments>'
```
*Rappel conceptuel (path traversal) :* un filtre qui cherche littéralement `..` peut être trompé si
le point est **URL-encodé** (`.` → `%2e`) : le filtre ne reconnaît pas la remontée, mais le serveur,
lui, **décode** `%2e` en `.` ensuite. C'est le même principe que « encoder n'est pas chiffrer » :
encoder change l'apparence, pas le sens. *(La cible et le chemin exact, c'est à vous de les
construire — la syntaxe exacte n'est pas notée, l'explication oui.)*

### Burp Suite — intercepter et rejouer des requêtes
Proxy entre le navigateur et le serveur : on **voit** et on **modifie** chaque requête.
- **Proxy → Intercept** : capturer une requête (p. ex. une inscription) avant qu'elle parte, et
  **éditer son corps** (ajouter/retirer un champ) avant de la laisser filer.
- **Repeater** : renvoyer une requête autant de fois qu'on veut, en la modifiant à chaque essai.
- Configurer le navigateur sur le proxy de Burp (par défaut `127.0.0.1:8080`) ; le navigateur
  préconfiguré de la VM pointe déjà dessus.

**Idée clé :** le formulaire affiché ne limite pas la **vraie** requête. On peut **ajouter un champ**
que le formulaire ne montre pas. Si le serveur le **recopie** sans filtrer, il fait une erreur de
conception (il aurait dû n'accepter qu'une **liste blanche** de champs).

---

## 5. Sources OSINT en ligne (lecture seule, §0.3)

Ces 5 sites ne font que **lire des registres déjà publics** : aucun scan, aucun identifiant testé.

| Site | Ce qu'on y lit | Repère |
|---|---|---|
| **`crt.sh`** | Sous-domaines via **Certificate Transparency** (journaux publics des certificats TLS). | `https://crt.sh/?q=%25.<domaine>` (le `%25` = `%` = joker) |
| **`web.archive.org`** | Anciennes versions d'un site public (Wayback Machine). | Coller l'URL d'un site pour voir son historique. |
| **`dnsbelgium.be`** | **whois** d'un domaine `.be` (titulaire, dates). | Formulaire whois. |
| **`mxtoolbox.com`** | DNS public : **MX**, **TXT/SPF**, etc. | Entrer un domaine. |
| **`osintframework.com`** | Annuaire « quel outil OSINT pour quel besoin ». | Arbre de catégories. |

**Pourquoi des sous-domaines intéressent un attaquant :** chacun (`vpn`, `webmail`, `admin`, `dev`,
`old`, `test`…) est une **surface d'entrée** de plus — un accès distant, une messagerie, ou un
environnement souvent **moins durci** que le site principal.

---

### Mémo des 4 questions (à répondre pour chaque constat)
1. **Preuve** — qu'est-ce qui le montre ? (la sortie utile)
2. **Condition d'accès** — anonyme / invité / compte fourni / public / déjà en ligne ?
3. **Risque** — qu'en ferait un attaquant ?
4. **Défense** — comment l'entreprise corrige / évite ça ?
