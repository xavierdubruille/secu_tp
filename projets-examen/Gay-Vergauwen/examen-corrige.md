# Corrigé & barème — Examen pratique Sécurité des réseaux

**Document réservé au correcteur** — Vergauwen Sean (HE202199) & Gay Edward (HE202251)
À lire avec `examen-enonce.md`.

> But de ce fichier : donner les **réponses attendues**, les **points**, le **temps** par mission et
> les **pièges**, pour **corriger vite** et discuter le travail à l'oral. C'est le **seul** document
> où l'on garde les renvois aux **TP** (TP1 = OSINT/métadonnées, TP2 = recon + CVE, TP5 = contrôle
> d'accès web) : ils aident à situer chaque question dans le cours.
>
> **Toutes les valeurs ci-dessous ont été vérifiées** sur les fichiers réellement livrés (exiftool /
> extraction / décodage). Elles sont exactes au moment de la conception.

---

## Vue d'ensemble

- **3 missions** : M1 (OSINT/métadonnées, TP1), M2 (recon active + CVE, TP2), M3 (contrôle d'accès,
  TP5). On suppose les autres TP faits ; ils ne sont pas évalués ici.
- **Temps de travail visé : ~70 min** (M1 ~22 + M2 ~26 + M3 ~22) dans un créneau de 2 h. Le reste est
  une marge. QCM (~6 min) = bonus.
- **Philosophie de notation** (comme en TP) : on note **l'explication**, pas le flag. Un flag sans
  explication ne rapporte pas les points d'explication.

**Répartition, dans chaque mission :** preuve/manip 40 %, condition d'accès 20 %, risque 20 %,
défense 20 %. Un constat juste mais non expliqué ≈ la moitié des points.

### Rappel : le sujet donne des *indices*, pas les outils

Le sujet ne nomme plus les outils (ils sont dans `cheat-sheet-outils.md`) : chaque étape est posée
sous forme d'**indice**. Table de correspondance **indice → outil attendu**, pour corriger vite :

| Mission / tâche | L'indice pointe vers | Outil(s) attendu(s) |
|---|---|---|
| 1.1 « le code en dit plus que la page » | voir le code source | clic droit → afficher la source |
| 1.2 « champs cachés qui/quand/quoi/où » | métadonnées de fichier | `exiftool` |
| 1.3 « ce qu'un fichier est réellement » | vrai type | `file` |
| 1.3 « un fichier greffé à l'intérieur » | contenu embarqué | `binwalk` / `unzip` |
| 1.3 « a l'air chiffré, ré-encodage réversible » | base64 | `base64 -d` |
| 1.3 « motif optique à décoder sans téléphone » | QR code | `zbarimg` |
| 1.4 « journaux publics de certificats » | Certificate Transparency | `crt.sh` |
| 2.1 « interroger les services, deviner la version » | détection de version | `nmap -sV` |
| 2.2 « partage de fichiers, connexion anonyme » | SMB en invité | `smbclient` |
| 2.3 i.1 « en-têtes de réponse » | bannière HTTP | `curl -I` |
| 2.3 i.2 « remontée `..`, point encodé, ne pas nettoyer le chemin » | path traversal | `curl --path-as-is` |
| 3.1 « où le navigateur garde une copie » | stockage client | DevTools → Session Storage |
| 3.2 « routes tapables à la main » | navigation forcée | URL `/#/administration` |
| 3.3 « ajouter un champ absent du formulaire » | recopie de champ | proxy d'interception (Burp) |

---

## Mission 1 — OSINT & métadonnées (6 pts) · ~22 min · *(TP1)*

| Attendu | Pts |
|---|---|
| **1.1** Vitrine : 2 personnes + rôles + format d'e-mail, **avec la source** (page) | 1 |
| **1.2** Métadonnées : auteur **+** logiciel **+** date **+** GPS, et **l'adresse** du siège déduite du GPS | 2 |
| **1.3** Fichier qui cache : vrai type (`file`), puis contenu caché extrait (`binwalk`/`unzip`, `base64 -d` **ou** `zbarimg`) | 1 |
| **1.4** `crt.sh` : 2 sous-domaines sensibles cités **et** pourquoi ils intéressent un attaquant | 1 |
| Tri **publié volontairement / fuite** + **1 défense** métadonnées | 1 |

**Réponses attendues (ce qui est réellement planté dans la cible VéloColis).**

- **1.1 — Équipe** (`equipe.html`) : **Margaux Dewit** (Fondatrice & CEO), **Tom Verlinden**
  (dispatch), **Lucie Moreau** (coursière & qualité). Format annoncé : `prenom.nom@velocolis.be`.
  **Facturation** (`contact.html`) : les factures passent par **Karim Haddad**,
  `invoices@velocolis.be`. *(Flag source HTML : voir table des flags.)*

- **1.2 — Photo** `img/coursier-dansaert.jpg` (`exiftool`) — **valeurs vérifiées** :
  `Artist = **Margaux Dewit**`, `Make = Apple`, `Model = **iPhone 13**`, `Software = 13.5.1`,
  `DateTimeOriginal = 2026:05:14 08:12:33` (**14/05/2026**), `UserComment =` un **flag**,
  `GPS = **50.8483 N / 4.3486 E**` → **Place Saint-Géry, 1000 Bruxelles** (le point de départ / siège
  de fait). *L'adresse déduite, pas juste les coordonnées, est exigée pour les 2 pts.*

- **1.2 — Document** `files/flyer-parrainage.pdf` (`exiftool`) — **valeurs vérifiées** :
  `Author = **nservais**` (= **Nathan Servais**, prestataire IT **absent** du site) ;
  `Creator`/`Producer` = **Microsoft® Word 2019** (Producer complet : `Microsoft® Word 2019 /
  VeloColis`) ; `CreationDate = 09/05/2026` ; `Keywords =` un **flag**. *Bonus (acceptés) :*
  `Title = Flyer parrainage VeloColis`, `Subject = Campagne parrainage Q2`.

- **1.3 — Fichier qui cache** : `file plan-tournee.png` → **PNG**, mais `binwalk`/`unzip` en sortent
  **`note-interne.txt`** : Margaux au salon Vélo-City (**Berlin**) **du 15 au 19 mars**,
  injoignable ; **Tom valide les paiements** en son absence ; portail **webmail.velocolis.be** ;
  **Projet Cargo**. *(Flag.)*
  - **`/interne/memo.txt`** : une chaîne « qui a l'air chiffrée » = en fait du **base64** ;
    `base64 -d` → le portail webmail (`login = prenom.nom`) + un **flag** (**encoder n'est pas
    chiffrer**).
  - **QR** `files/qr-parrainage.png` (`zbarimg`) → `https://velocolis.be/parrainage?flag=...` : une
    URL de parrainage + un **flag**.
  - **`robots.txt`** : révèle `/interne/` et `/vc-admin/`. `robots.txt` n'est pas une serrure, juste
    un **panneau indicateur** (une page de **staging** s'y trouve, avec un flag).

- **1.4 — En ligne** : `crt.sh` sur `ephec.be` → sous-domaines (`webmail`, `vpn`, `dev`…) et
  **pourquoi** ils intéressent un attaquant (chacun = une **surface d'entrée** supplémentaire :
  portail d'accès distant, interface de messagerie, environnement moins durci…).

**Le profil « fraude au CEO » (très bon point à l'oral).** La cible permet de reconstituer une
attaque complète : viser **Karim** (il paie), au nom de **Margaux** (CEO), en imitant
**`margaux.dewit@velocolis.be`** (format déduit), **quand** elle est injoignable (**15–19 mars**,
salon), avec des détails internes crédibles (**Projet Cargo** ; « Tom valide les paiements »), via le
portail **webmail.velocolis.be**. C'est exactement la chaîne du **TP1**, sur notre propre cible.

**Les 7 flags (optionnels, `VLC{...}`) :**

| Où | Geste | Flag |
|---|---|---|
| Accueil, commentaire HTML | afficher la source | `VLC{clic_droit_afficher_la_source}` |
| `/interne/memo.txt` | `base64 -d` | `VLC{le_base64_nest_pas_du_chiffrement}` |
| `/vc-admin/` (via `robots.txt`) | navigateur | `VLC{robots_txt_nest_pas_une_serrure}` |
| Photo, champ EXIF `UserComment` | `exiftool` | `VLC{une_photo_connait_ta_position}` |
| PDF, champ `Keywords` | `exiftool` | `VLC{les_metadonnees_balancent_lauteur}` |
| `note-interne.txt` dans le PNG | `binwalk`/`unzip` | `VLC{un_png_peut_cacher_un_zip}` |
| QR `qr-parrainage.png` | `zbarimg` | `VLC{le_carre_noir_et_blanc_parle}` |

**Commandes de référence (correcteur).**
```
exiftool coursier-dansaert.jpg          # Artist, Model, GPS, UserComment
exiftool flyer-parrainage.pdf           # Author=nservais, Creator=Word 2019, Keywords
file plan-tournee.png                   # => PNG
unzip plan-tournee.png                  # (ou binwalk -e) => note-interne.txt
base64 -d interne/memo.txt              # => portail + flag
zbarimg files/qr-parrainage.png         # => URL + flag
# crt.sh (en ligne, lecture seule) : https://crt.sh/?q=%25.ephec.be
```

**Défense attendue (au moins une sur les métadonnées).** Nettoyer les fichiers avec **`mat2`** avant
publication ; ne rien publier d'interne ; retirer `/interne/` et la page de staging ; ne **jamais**
compter sur `robots.txt` pour cacher quelque chose.

**Pièges / ce qui ne doit pas passer.** Donner le GPS **sans** en déduire l'adresse ; confondre
**base64** (réversible) et **chiffrement** ; aller **sonder** un vrai domaine au lieu de **lire**
crt.sh (hors cadre) ; prendre un flag `VLC{...}` pour une réponse.

---

## Mission 2 — Recon active + CVE (8 pts) · ~26 min · *(TP2)*

| Attendu | Pts |
|---|---|
| **2.1** `nmap -sV` sur 2 hôtes : port/proto + service + **produit/version** (ou « non identifié ») | 2 |
| **2.1** Rappel d'une **limite** du scan (UDP, ports hors sélection ; « vivant » ≠ « aucun port ») | 1 |
| **2.2** SMB : partage **public** lu **en invité** + l'**info interne** trouvée (compte de service) | 1 |
| **2.2** **Condition d'accès** nommée (invité) + **défense** (droits par partage, moindre privilège) | 1 |
| **2.3** Version relevée (`curl -I`) + **preuve** du path traversal (`/etc/passwd` lu) | 2 |
| **2.3** Explication `%2e` (contourne le filtre anti-`..`) + **impact réel** (lecture ≠ shell) + correction | 1 |

**Réponses-types.**
- **2.1** `nmap -sV` donne, par hôte : port/proto, service, et **produit + version** quand la
  bannière le permet (sinon « non identifié » — c'est une réponse **acceptée**). **Limite** à
  rappeler : un scan TCP par défaut **ne teste pas l'UDP**, ni les ports hors de la sélection par
  défaut ; « hôte vivant » **≠** « aucun port intéressant ».
- **2.2** `curl -I` sur le serveur Apache renvoie une bannière **Apache/2.4.49** → **CVE path
  traversal du TP2** (CVE-2021-41773). Le **partage public** SMB se lit **en invité** (`-U '%' -N`) ;
  on y trouve une **info interne** (p. ex. un **compte de service**). Le **refus** sur un partage
  `staff` en invité est **normal**, pas une panne. **Condition d'accès** = **invité/anonyme** (≠
  compte fourni). **Défense** = droits **par partage**, **moindre privilège**, pas de partage
  anonyme en écriture.
- **2.3** Le **`%2e`** est décodé en `.` **après** la vérification anti-`..`, d'où le contournement
  (lien direct avec « encoder n'est pas chiffrer »). **Impact réel** : on **lit** des fichiers
  (`/etc/passwd`), on n'obtient **pas** de shell, et `/etc/passwd` **ne contient pas** les mots de
  passe. **Correction** : **patch** vers une version corrigée + config restrictive
  (`require all denied` hors racine, `mod_rewrite` qui bloque l'encodage, etc.).

**Commandes de référence (correcteur).**
```
nmap -sV <ip1> <ip2>                                  # services + versions
smbclient -L //<ip> -U '%' -N                         # partages, en invité
smbclient //<ip>/public -U '%' -N -c 'ls; get <fichier> -'
curl -sS -I http://127.0.0.1:8080/                    # bannière : Apache/2.4.49
curl -sS --path-as-is 'http://127.0.0.1:8080/icons/.%2e/.%2e/.%2e/.%2e/etc/passwd'
```

**Pièges.** Scanner hors périmètre (les `.1` sont des **passerelles**, pas des cibles) ; conclure
« vulnérable » **juste sur la bannière** sans **prouver** par le test ; dire « sans
authentification » pour **tout** alors que la condition d'accès diffère (invité vs compte fourni).

---

## Mission 3 — Contrôle d'accès web (6 pts) · ~22 min · *(TP5)*

> **Famille OWASP** : les trois tâches sont des facettes de **A01:2021 — Broken Access Control**
> (le risque web n°1 du classement OWASP), vu au **TP5** sur Juice Shop. On couvre : **accès
> horizontal** (IDOR), **accès vertical par navigation forcée**, et **élévation de privilège par
> recopie de champ (mass assignment)**.

| Attendu | Pts |
|---|---|
| **3.1 IDOR** : `bid` repéré en Session Storage, modifié, **panier d'un autre** affiché (preuve texte) | 1 |
| **3.1** IDOR expliquée : le serveur doit vérifier **à chaque requête** que l'objet **appartient** à l'utilisateur | 1 |
| **3.2 Navigation forcée** : atteindre `/#/administration` en simple client + distinguer **caché ≠ protégé** | 1 |
| **3.3 Mass assignment** : inscription avec `"role":"admin"` → **compte admin** (requête + résultat) | 2 |
| **3.3** Défense : **liste blanche** des champs, `role` fixé **côté serveur**, jamais depuis la requête | 1 |

**Réponses-types.**

- **3.1 — IDOR** (*Insecure Direct Object Reference*). Dans Juice Shop, l'identifiant de panier
  **`bid`** est stocké **côté client** (DevTools → **Application → Session Storage**). En le
  remplaçant par `bid ± 1` et en rechargeant `/#/basket`, on affiche le **panier d'un autre client**.
  **Preuve attendue (texte)** : l'ancienne et la nouvelle valeur de `bid`, et une description/collage
  du contenu affiché (articles d'un autre). **Mécanisme** : un identifiant venu du **client** suffit
  à accéder à l'objet, car le serveur **ne revérifie pas la propriété**. **Défense** : contrôle
  **côté serveur**, **à chaque requête**, **deny by default** (vérifier que l'objet appartient à
  l'utilisateur **authentifié**).

- **3.2 — Navigation forcée** (*forced browsing* / function-level access control). Le menu client
  n'affiche pas la section admin, mais la **route** `http://127.0.0.1:3001/#/administration` est
  **tapable à la main**. En simple client, on **atteint la page** : le lien était seulement **caché**,
  pas **protégé**. **Nuance à valoriser (oral)** : l'étudiant fin remarquera que les **données**
  sensibles de l'API (liste des utilisateurs) sont, elles, **refusées côté serveur** (401) — ce qui
  est le **bon** comportement : la leçon est que **cacher une route n'est pas un contrôle d'accès**,
  seul le contrôle **serveur** en est un. **Défense** : garde d'accès **côté serveur** sur la
  fonction **et** sur ses données ; ne jamais s'appuyer sur l'obscurité du lien.

- **3.3 — Mass assignment**. Le serveur **recopie** un champ (`role`) envoyé par le client lors de
  l'inscription. En interceptant **sa propre inscription** (Burp) et en ajoutant `"role":"admin"` au
  corps JSON (`POST /api/Users`), on se crée **un compte admin**. **Preuve attendue (texte)** : la
  **requête modifiée** (corps JSON avec le champ ajouté) collée, **et** le résultat (compte
  effectivement admin : accès admin, rôle renvoyé par l'API). **Défense** : n'accepter qu'une **liste
  blanche** de champs à l'inscription (`email`, `password`), et **fixer `role` côté serveur**, jamais
  depuis la requête.

**Transversal (attendu dans l'explication, à vérifier) :** distinction **authentification** (prouver
qui on est) vs **autorisation** (ce qu'on a le droit de faire). Les trois failles sont des échecs
d'**autorisation**.

**Commandes / gestes de référence (correcteur).**
```
# 3.1 IDOR
F12 -> Application -> Session Storage -> valeur 'bid' -> +1 / -1 -> recharger /#/basket
# 3.2 Navigation forcee
naviguer vers http://127.0.0.1:3001/#/administration  (en simple client)
# 3.3 Mass assignment
POST /api/Users  avec  {"email":"...","password":"...","role":"admin"}   (Burp Repeater ou curl)
```

**Pièges.** Confondre **authentification** et **autorisation** ; croire qu'une page d'admin
**cachée** est **protégée** (cacher ≠ protéger) ; pour l'IDOR, rendre une **capture** au lieu de
**coller la valeur modifiée** (le sujet demande du texte) ; travailler sur la cible `unsafe` au lieu
de la cible **`ctf`** (`:3001`).

---

## QCM (bonus, +2 max) · ~6 min

**QCM (4 × 0,25 pt) — une seule bonne réponse.**

| Q | Réponse | Pourquoi |
|---|---|---|
| **Q1** | **B** (active) | Elle **interroge directement** les systèmes ; la passive ne fait que lire des sources déjà publiques. |
| **Q2** | **A** (rien) | Le base64 est **réversible par tous** ; aucune confidentialité. |
| **Q3** | **B** (aucune authentification) | Accès **anonyme/invité** : pas de compte, pas de secret. |
| **Q4** | **C** (bloqué) | **default-deny** : si ce n'est pas explicitement autorisé, c'est refusé. |

**Questions ouvertes (2 × 0,5 pt) — modèle de réponse.**

- **Q5.** **Non.** La bannière **suggère** (elle donne une version associée à une CVE connue), mais il
  faut aussi la **condition** (config permissive) et surtout **le prouver par un test** (ici, lire
  `/etc/passwd`). *Version annoncée ≠ exploitabilité confirmée* — et une bannière peut même être
  **falsifiée**. *(0,5 si l'idée « suggère mais ne prouve pas » + « il faut tester » ; 0,25 si l'une
  des deux.)*
- **Q6.** **IDOR** = un identifiant **venu du client** référence directement un objet, et le serveur
  **ne revérifie pas la propriété**. Le serveur aurait dû vérifier, **à chaque requête**, que l'objet
  demandé **appartient bien à l'utilisateur authentifié** (contrôle serveur, deny by default). *(0,5
  si définition + « vérifier la propriété à chaque requête » ; 0,25 si l'un des deux.)*

*Barème QCM : total arrondi au quart de point, plafonné à **+2**.*

---

## Notes pour la correction

- **Preuves en texte, pas de captures.** Le sujet demande un **copier-coller** des sorties utiles ou
  une description précise. Une capture seule, sans lecture du résultat, ne vaut pas les points de
  preuve. Ne pénalisez pas une capture **accompagnée** d'explication, mais le texte est la norme.
- **Indices → outils.** Utilisez la table en tête de corrigé : l'étudiant n'avait pas le nom de
  l'outil, seulement un indice + la cheat sheet. **Noter le bon choix d'outil** fait partie de la
  manip.
- **Cohérence allowlist ↔ sujet.** Seuls les sites du §0.3 sont nécessaires, et uniquement en
  mission 1. Si un étudiant dit avoir eu besoin d'autre chose en ligne, c'est qu'il est sorti du
  cadre.
- **Un seul port 8080 à la fois.** Vérifier qu'il a bien arrêté une cible avant d'en lancer une autre
  (sinon « port déjà pris »). Ce n'est pas une erreur si c'est documenté.
- **Rien au-delà du cours.** Toutes les manips et tous les outils ont été vus en **TP1, TP2 ou TP5**.
  Aucune connaissance externe n'est requise pour viser 18-20.
- **Entretien oral.** Demander, sur une mission au choix, de ré-expliquer *condition d'accès → risque
  → défense*. C'est là qu'on distingue « a trouvé le flag » de « a compris ».
