# Justifications pédagogiques & passe de cohérence

**Projet : conception d'un examen** — Vergauwen Sean (HE202199) & Gay Edward (HE202251)
Cours de M. Dubruille — EPHEC · *document interne (auteurs + correcteur)*

> But : justifier **chaque choix** de l'examen par rapport à ce qui est vu **en cours** (TP1 OSINT,
> TP2 recon + CVE, TP5 contrôle d'accès web), montrer comment le **retour du prof** a été intégré, et
> consigner la **passe de cohérence**.

---

## A. Réponse point par point au retour du prof

| # | Retour | Ce qui a été fait |
|---|---|---|
| 1 | Distinguer **ce qui est attendu de l'élève** (à connaître) de **ce qu'on fournit** | Nouvelle section **« 2. Ce qui est évalué »** dans l'énoncé : un tableau « à maîtriser = les 4 questions (noté) » vs « fourni = la syntaxe des outils (cheat sheet, non noté) ». Répété en tête de corrigé. |
| 2 | Énoncés **comme dans les TP** | Chaque tâche est posée en style TP : un **objectif** court à l'impératif + un **indice** + le rappel explicite des **4 questions** (preuve / condition d'accès / risque / défense) dans la fiche. *(Voir point ouvert O1.)* |
| 3 | **Éviter les screenshots** pour les preuves | L'énoncé demande partout un **copier-coller de la sortie utile** ou une description ; la fiche fournit des blocs de code à remplir. Mission 3 (qui réclamait des captures) convertie en **preuves texte** (valeur modifiée / requête modifiée collées). Note dédiée dans le corrigé. |
| 4 | **Cheat sheet** détaillée pour ne pas trop pointer | `cheat-sheet-outils.md` : tous les outils, syntaxe de base, options utiles, **exemples génériques** (`<cible>`, `fichier.ext`). Détaillée pour servir de vraie référence, **sans aucune réponse** de l'examen. |
| 5 | **Indices** au lieu de nommer l'outil, **variés** et pas trop basiques | Plus aucun nom d'outil dans les tâches. Indices de **types différents** : observation (1.1), questions rhétoriques (1.2), principe/analogie (1.3), concept théorique (1.4, Certificate Transparency), description de capacité (2.1), catégorie de service (2.2), raisonnement multi-étapes (2.3), enquête (3.1), principe « caché ≠ protégé » (3.2), déduction (3.3). |
| 6 | **Fiche .md** avec titres de tableaux, sans donner les réponses | `fiche-rendu.md` : squelette par mission, tableaux à en-têtes (colonnes = les 4 questions là où c'est pertinent), cellules vides `_…_`. Aucune valeur de réponse ; les intitulés ne reprennent que ce que l'énoncé demande déjà. |
| 7 | **Retirer les mentions de TP** sauf dans le corrigé | Énoncé, cheat sheet et fiche : **zéro** mention de TP (« comme en TP », « vu au TP2 », « la chaîne du TP1 »… supprimés ou reformulés). Corrigé : **TP conservés** (TP1/2/5) + table « indice → outil » pour corriger vite. |
| 8 | **Mission 3** à développer, sur les **OWASP les plus faites au TP5** | Mission 3 passée de 2 à **3 tâches**, toutes **A01:2021 — Broken Access Control** (le n°1 OWASP) : **IDOR** (accès horizontal), **navigation forcée** vers l'admin (accès vertical), **mass assignment** (élévation de privilège). Point transversal **authentification vs autorisation**. |
| 9 | QCM = **4 QCM + 2 ouvertes** | QCM refait : **Q1–Q4** à choix multiple (4 options, une bonne), **Q5–Q6** ouvertes (bannière ≠ preuve ; définition IDOR). Barème : 4 × 0,25 + 2 × 0,5 = **+2**. |
| 10 | **Grosse passe de cohérence** + **.md de justifications** | Ce document (sections B, C, D). |

---

## B. Justifications par mission (ancrage dans le cours)

### Mission 1 — OSINT & métadonnées *(TP1)*
- **Phase couverte :** reconnaissance **passive/externe** d'un test d'intrusion (information gathering).
- **Compétences :** lire une vitrine (humain = surface d'attaque), extraire des **métadonnées**
  (`exiftool`), reconnaître le **vrai type** d'un fichier (`file`), distinguer **encodage** et
  **chiffrement** (base64), décoder un **QR**, comprendre que `robots.txt` **indique** au lieu de
  **protéger**, lire les **journaux de certificats** (Certificate Transparency) sans toucher au
  serveur.
- **Fil rouge « fraude au CEO » :** la cible est construite pour que toutes les fuites **convergent**
  vers un scénario d'ingénierie sociale réaliste (viser Karim qui paie, au nom de Margaux absente).
  C'est la logique du TP1, rejouée sur une cible **fictive** et **locale** : aucun vrai système,
  aucune vraie personne (voir mentions légales de la cible + art. 550bis/314bis/550ter rappelés).
- **Angle défense/RGPD :** la fuite de métadonnées (auteur, GPS, outil interne non public) est un cas
  concret de données qui ne devraient pas être publiques → défense `mat2`, hygiène de publication.

### Mission 2 — Recon active + faiblesse connue *(TP2)*
- **Phase couverte :** reconnaissance **active** (on **touche** la cible) + exploitation **prouvée**
  d'une **vulnérabilité connue**.
- **`nmap -sV` :** différence « ouvert/fermé » vs **détection de version** ; limites d'un scan par
  défaut (**UDP** non testé, ports hors sélection) — concept de **couverture** d'un scan.
- **SMB en invité :** notion centrale de **condition d'accès** (anonyme vs compte) ; un **refus** est
  le **bon** comportement, pas une panne — on évalue la capacité à **nommer** la condition.
- **CVE path traversal (Apache 2.4.49, CVE-2021-41773) :** mappe **A06:2021 — Vulnerable & Outdated
  Components**. Point clé : **bannière = indice, test = preuve**. Le `%2e` relie directement au fil
  « **encoder n'est pas chiffrer** » du TP1 (encoder change l'apparence, pas le sens). **Impact
  réaliste** enseigné : lecture de fichier **≠** shell ; `/etc/passwd` ne contient pas les mots de
  passe → on n'exagère pas la portée d'une faille.

### Mission 3 — Contrôle d'accès web *(TP5)*
- **Famille OWASP :** **A01:2021 — Broken Access Control** (risque web n°1). Trois facettes
  complémentaires :
  1. **IDOR** (`bid` en Session Storage) — accès **horizontal** (données d'un autre). *(Aussi
     OWASP API Top 10 — API1: Broken Object Level Authorization.)*
  2. **Navigation forcée** vers `/#/administration` — accès **vertical** / **function-level access
     control** ; incarne le principe du cours « **cacher ≠ protéger** ».
  3. **Mass assignment** (`"role":"admin"` ajouté à l'inscription) — **élévation de privilège** par
     recopie de champ non maîtrisée. *(Aussi OWASP API Top 10 — API6: Mass Assignment.)*
- **Pourquoi ces trois :** ce sont les exercices d'access control les plus **classiques** sur Juice
  Shop (donc les plus probables en TP5), et ensemble ils montrent qu'une **même cause** (contrôle
  d'accès fait côté client / non revérifié côté serveur) se décline en plusieurs attaques.
- **Défense commune :** contrôle **côté serveur**, **à chaque requête**, **deny by default**, **liste
  blanche** des champs. On relie tout au couple **authentification ≠ autorisation**.

---

## C. Justification des choix transversaux

- **Barème 40/20/20/20** (preuve / condition / risque / défense) : traduit la consigne « on note
  l'**explication**, pas le flag ». Un flag seul ne donne jamais les points d'explication.
- **Indices + cheat sheet** : sépare **« savoir quel outil/approche convient »** (évalué) de
  **« retenir la syntaxe »** (fourni). On teste le raisonnement, pas la mémoire. Les indices sont de
  **registres variés** pour éviter l'automatisme et calibrer la difficulté.
- **Preuves en texte, pas de captures** : une sortie collée prouve qu'on sait **lire** le résultat ;
  c'est **vérifiable** (copiable, recherchable) et conforme au **reporting** professionnel (constat +
  extrait de preuve). Ça évite la capture « décorative » sans compréhension.
- **Flags optionnels** : un `VLC{...}` **prouve qu'on a trouvé**, pas qu'on a compris → jamais
  l'essentiel des points.
- **Default-deny (allowlist de 5 sites)** : l'**environnement** d'examen illustre lui-même la notion
  testée en **QCM Q4** ; cohérence cours ↔ dispositif. Les 5 sites sont en **lecture seule** sur des
  registres **publics** → on reste dans le **cadre légal**.
- **Cadre légal explicite** : rappel art. 550bis/314bis/550ter + cibles **fictives/locales** → on
  enseigne l'**éthique** en même temps que la technique.

---

## D. Passe de cohérence (vérifications effectuées)

### D.1 — Totaux et minutage

| Contrôle | Résultat |
|---|---|
| M1 interne : 1 + 2 + 1 + 1 + 1 | **6** ✓ |
| M2 interne : 2 + 1 + 1 + 1 + 2 + 1 | **8** ✓ |
| M3 interne : 1 + 1 + 1 + 2 + 1 | **6** ✓ |
| Total missions | **20** ✓ |
| QCM : 4 × 0,25 + 2 × 0,5 | **+2** ✓ |
| Minutage : 22 + 26 + 22 | **70 min** ✓ (+ QCM ~6, dans un créneau de 2 h) |

### D.2 — Valeurs plantées **vérifiées sur les fichiers livrés**

Vérifié avec extraction / lecture de métadonnées / décodage : **tout concorde avec le corrigé**.

| Fichier | Vérifié | Valeur confirmée |
|---|---|---|
| `coursier-dansaert.jpg` | EXIF | Artist = Margaux Dewit · iPhone 13 · 2026-05-14 08:12 · GPS 50.8483 N / 4.3486 E · flag `UserComment` |
| GPS → adresse | report carte | 50.8483 / 4.3486 ≈ **Place Saint-Géry, 1000 Bruxelles** ✓ |
| `flyer-parrainage.pdf` | métadonnées | Author = nservais · Creator/Producer = Word 2019 · 2026-05-09 · flag `Keywords` |
| `plan-tournee.png` | type + extraction | PNG contenant `note-interne.txt` (zip greffé) · flag |
| `interne/memo.txt` | `base64 -d` | portail webmail + flag `le_base64_nest_pas_du_chiffrement` |
| `qr-parrainage.png` | décodage QR | `https://velocolis.be/parrainage?flag=…` |
| `index.html` | source | commentaire HTML + flag `clic_droit_afficher_la_source` |
| `vc-admin/` + `robots.txt` | lecture | staging exposé + flag `robots_txt_nest_pas_une_serrure` |

> **Détail trouvé en plus** (bonus, noté dans le corrigé) : le PDF porte aussi `Title = Flyer
> parrainage VeloColis` et `Subject = Campagne parrainage Q2` — enrichit la trouvaille 1.2 sans rien
> changer au barème.

### D.3 — Cohérence interne

- **Port 8080 partagé** (M1 site / M2 Apache) : documenté dans l'énoncé **et** le `README` de la
  cible (« une cible à la fois », `docker compose down`). Cohérent.
- **Allowlist ↔ besoins** : seul **`crt.sh`** est strictement nécessaire (tâche 1.4) ; les 4 autres
  sites sont des ressources OSINT d'appoint. Aucune tâche n'exige un site hors liste.
- **Indices ↔ cheat sheet** : chaque indice de l'énoncé a un outil correspondant **présent** dans la
  cheat sheet (table de correspondance en tête de corrigé pour le vérifier).
- **Fiche ↔ énoncé** : chaque section de la fiche correspond à une tâche de l'énoncé ; aucune cellule
  ne révèle de réponse.
- **Cible `ctf` (M3)** : bien `:3001` partout (énoncé, corrigé, fiche) ; piège « cible `unsafe` »
  signalé.

---

## E. Points ouverts (à valider avec le prof)

- **O1 — « Exactement comme les TP ».** Nous n'avons pas réinséré le **gabarit exact** des énoncés de
  TP (nous ne l'avions pas sous la main en rédigeant) : nous avons suivi la **méthodologie** décrite
  (objectif + 4 questions). *À faire :* aligner la mise en forme sur le gabarit réel des TP si M.
  Dubruille le fournit (titres, numérotation, encadré « rappel »).
- **O2 — Pondération M3.** Nous avons donné IDOR 2 / navigation forcée 1 / mass assignment 3 (par
  difficulté et temps). À ajuster si le TP5 insiste davantage sur l'une des trois.
- **O3 — Nuance navigation forcée.** Sur Juice Shop, la **route** admin s'atteint, mais l'**API** des
  utilisateurs est, elle, refusée côté serveur (bon comportement). La tâche l'assume (leçon : la
  route cachée n'est pas un contrôle). Si on veut un « admin » pleinement exploitable, enchaîner avec
  le compte admin de la tâche 3.3.
