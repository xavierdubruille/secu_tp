# Examen pratique — Sécurité des réseaux

**Projet : conception d'un examen** — Vergauwen Sean (HE202199) & Gay Edward (HE202251)
Cours de M. Dubruille — EPHEC

> Ceci est le **sujet**. Le corrigé et le barème sont dans un fichier séparé (réservé au correcteur).
> Deux documents vous accompagnent **pendant toute l'épreuve** :
> - **`cheat-sheet-outils.md`** — la boîte à outils : ce que fait chaque outil et sa syntaxe de base.
>   Vous n'avez **aucune commande à connaître par cœur** : tout est là.
> - **`fiche-rendu.md`** — le squelette de votre rendu, à compléter.

---

## 0. La VM d'examen (à lire avant de commencer)

L'examen se fait **dans la VM Kali fournie**, **2 h**, **sans accès à Internet** sauf la courte
liste de sites du §0.3. Tout est déjà installé et préchargé : vous ne téléchargez rien.

### 0.1 Cibles préchargées (Docker)

La cible de la **mission 1 est fournie** (site **VéloColis**, dans `projet/cible-osint/`). Les
missions 2 et 3 s'appuient sur des **cibles d'entraînement standard** : l'infra de la mission 2 est
neutre, et le portail de la mission 3 est **OWASP Juice Shop** (il affiche son propre nom, on
travaille dessus tel quel).

| Rôle dans le scénario | Dossier / image | Adresse |
|---|---|---|
| Site public + fichiers de VéloColis (mission 1) | `cible-osint/` (nginx, **fournie**) | `http://localhost:8080` |
| Infra interne (mission 2) | image `reconnaissance-reseau` | réseaux `172.21.0.0/24`, `172.22.0.0/24` |
| Serveur web vulnérable (mission 2) | image `apache-cve` | `http://127.0.0.1:8080` |
| Portail de suivi de colis (mission 3) | Juice Shop **mode `ctf`** | `http://127.0.0.1:3001` |

Images à précharger dans la VM : **`nginx:alpine`** (cible VéloColis), les images de l'infra
interne et **Juice Shop `ctf`**. Le dossier `cible-osint/` (avec son `README`) accompagne ce sujet.

> **⚠ Un seul port 8080 à la fois.** Le site (mission 1) et le serveur Apache (mission 2) écoutent
> tous les deux sur **8080**. Lancez **une cible à la fois** et faites `docker compose down`
> avant de passer à la suivante. (Ce n'est pas une erreur de votre part si vous voyez
> « port déjà pris » : c'est le signe qu'une cible tourne encore.)

### 0.2 Outils

La **boîte à outils Kali habituelle** est préinstallée (analyse de fichiers, réseau, web, un
navigateur avec ses outils de développement, un proxy d'interception). **Aucun outil nouveau** :
tout ce dont vous avez besoin est **documenté dans `cheat-sheet-outils.md`**. Reportez-vous-y dès
qu'un indice vous oriente vers un type d'outil.

### 0.3 Pare-feu : tout est bloqué sauf cette liste (default-deny)

Comme pendant un vrai examen, le pare-feu **bloque Internet par défaut**. Seuls ces sites, en
**lecture seule**, passent — ils ne servent qu'au volet OSINT (mission 1) :

| Site autorisé | Pourquoi |
|---|---|
| `crt.sh` | sous-domaines publics via Certificate Transparency |
| `web.archive.org` | anciennes versions d'un site public (Wayback) |
| `dnsbelgium.be` (whois) | whois d'un domaine `.be` |
| `mxtoolbox.com` | DNS public (MX, TXT/SPF) |
| `osintframework.com` | annuaire d'outils OSINT (« quel outil pour quoi ») |

Tout le reste (moteurs de recherche, assistants IA, dépôts de code, réseaux sociaux, un vrai site
d'entreprise…) est **bloqué**. Ces 5 sites ne font que **lire des registres déjà publics** : on ne
sonde, ne scanne et ne teste **aucun identifiant** sur un serveur réel.

---

## 1. Le scénario

**VéloColis SRL** est une petite entreprise bruxelloise de livraison à vélo (suivi de colis en
temps réel). Elle nous mandate pour un **audit de sécurité autorisé**, de la reconnaissance externe
jusqu'à son application cliente. On suit une logique d'audit classique : **externe → infra →
appli**. À chaque étape, on ne s'arrête pas au « ça marche » : on explique **ce que ça prouve**,
**à quelle condition on y a accès**, **le risque**, et **la défense**.

**Cadre légal (à ne jamais oublier).** Tout se fait **dans la VM**, sur les **cibles fournies**, ou
en **lecture seule** sur des sources déjà publiques pour l'OSINT. Rejouer ces techniques sur un vrai
site, un vrai réseau ou un compte qui n'est pas à vous est une **infraction** en Belgique
(art. 550bis, 314bis, 550ter), même « pour voir ».

---

## 2. Ce qui est évalué (lisez attentivement)

**L'examen teste votre raisonnement de sécurité, pas votre mémoire des commandes.**

### Ce que vous devez maîtriser — *c'est ça qui est noté*
Pour **chaque** constat, les **4 questions** du cours :

| Question | Ce qu'on attend |
|---|---|
| **Preuve** | Qu'est-ce qui prouve le constat ? (la sortie utile, l'observation précise) |
| **Condition d'accès** | À quelle condition y accède-t-on ? (anonyme / invité / compte fourni / public / déjà en ligne…) |
| **Risque** | Qu'en ferait concrètement un attaquant ? |
| **Défense** | Comment l'entreprise corrige ou évite le problème ? |

### Ce qu'on vous fournit — *ce n'est pas à retenir*
La **syntaxe exacte** des outils est dans `cheat-sheet-outils.md`. On ne vous demande **jamais** une
commande par cœur. Certaines tâches ont un **indice** court ; à vous d'**identifier le bon outil**
et de l'utiliser à l'aide de la cheat sheet.
Trouver le bon outil fait partie de l'exercice ; l'avoir mémorisé, non.

### Le rendu
Complétez **`fiche-rendu.md`** (une section par mission). Pour chaque constat :

- **La preuve en texte.** Collez les **lignes de sortie utiles** (pas tout le flot) ou décrivez
  précisément ce que vous avez observé. **Pas de capture d'écran** : un **copier-coller** de la
  sortie, bien situé, vaut mieux — il prouve que vous savez **lire** le résultat, pas seulement le
  produire.
- **Les 4 questions** ci-dessus, à chaque fois.

Durée indicative : **~70 min** de travail (M1 ~22 + M2 ~26 + M3 ~22). Le reste du créneau de 2 h est
une marge pour lire, rédiger et vérifier. Le QCM (~6 min) est un **bonus**.

> *Flags.* Certaines trouvailles contiennent un **flag** au format `VLC{...}` (optionnels). Un flag
> **prouve que vous avez trouvé, pas que vous avez compris** : il ne rapporte pas, à lui seul, les
> points d'explication. Collez-le si vous l'avez, mais l'explication reste l'essentiel.

---

## Mission 1 — Reconnaissance de VéloColis (OSINT & métadonnées) · ~22 min · /6

Cible : le site public de **VéloColis** en local (`http://localhost:8080`) et ses fichiers. Lancez-le
avec `docker compose up -d` depuis `cible-osint/`, puis ouvrez `http://localhost:8080`. Partie en
ligne : uniquement les sites autorisés du §0.3, **en lecture seule**.

**1.1 — La vitrine.**
Relevez **deux personnes et leurs rôles**, et le **format des adresses e-mail** de l'entreprise.
Indiquez la **source** (quelle page).

**1.2 — Les métadonnées.**
Sur **une photo** *et* **un document** publiés par l'entreprise, retrouvez **qui** a produit le
fichier, avec **quel logiciel**, **quand**, et s'il y a une **position GPS**. À partir du GPS,
déduisez **où se trouve le siège** — *une adresse*, pas juste des coordonnées.

**1.3 — Un fichier qui cache quelque chose.**
Un des fichiers publiés contient **plus** que ce qu'il montre. Révélez ce contenu caché et dites ce
qu'un **fraudeur** en apprendrait.

**1.4 — En ligne, en lecture seule.**
Sur un domaine public de votre choix (p. ex. `ephec.be`), citez **deux sous-domaines** qui
intéresseraient un attaquant (`vpn`, `webmail`, `admin`, `dev`, `old`, `test`…) et dites **pourquoi**.

**Dans la fiche (mission 1) :** pour **chaque** trouvaille, la **source** et si c'est **publié
volontairement** ou une **fuite** ; puis les 4 questions. Terminez par **au moins une défense** côté
entreprise portant sur les **métadonnées**.

---

## Mission 2 — L'infra interne (reconnaissance active + une faiblesse connue) · ~26 min · /8

Cible : les serveurs internes (`172.21.0.0/24`, `172.22.0.0/24`) puis le serveur Apache
(`http://127.0.0.1:8080`, image `apache-cve`). **Audit interne autorisé** : jamais une IP publique,
jamais le réseau de l'école.

**2.1 — Cartographier (un extrait).**
Sur **deux hôtes** désignés par le surveillant, relevez pour chacun : **port/proto**, **service**,
et **produit + version** (ou « non identifié » si le scan ne le donne pas). Rappelez **ce qu'un scan
par défaut ne teste pas**.

**2.2 — Faire parler un service de partage.**
Un des hôtes **partage des fichiers** sur le réseau. Listez ses partages **sans fournir de compte**
(en « invité », anonyme), puis **lisez le partage public**. Quel partage se lit **sans
authentification** ? Quelle **information interne** y traîne (p. ex. de quoi deviner un **compte de
service**) ?

**2.3 — Une version → une faiblesse connue → une preuve.**
Lisez d'abord ce que le serveur Apache **annonce de lui-même** (sa **bannière**) et relevez sa
**version**. Cette version précise traîne une **faiblesse publiquement documentée** qui laisse
**lire des fichiers hors de la racine web**. **Prouvez-la vous-même** sur la cible locale : faites
renvoyer au serveur un **fichier système connu, situé hors du site**. Expliquez ensuite **pourquoi**
le **ré-encodage d'un caractère** suffit à tromper un filtre naïf (le lien avec « encoder n'est pas
chiffrer »), l'**impact réel** (lire un fichier ≠ obtenir un shell ; et ce fichier-là ne contient
pas les mots de passe), puis la **correction**.

**Dans la fiche (mission 2) :** la **petite carte** (2 hôtes), le **constat SMB** (condition d'accès
+ risque + défense) et la **faiblesse Apache** (preuve + impact + correction). **Une défense par
point.**

---

## Mission 3 — Le portail de suivi de colis (contrôle d'accès web) · ~22 min · /6

Cible : le portail client `http://127.0.0.1:3001` (Juice Shop en mode `ctf`). Créez-vous d'abord un
**compte client normal**. Les trois failles de cette mission relèvent de la même grande famille : le
**contrôle d'accès défaillant** (c'est, aujourd'hui, le risque web n°1). On va le voir sous trois
angles : **accès horizontal** (voir les données d'un autre), **accès vertical par URL** (atteindre
une zone réservée) et **élévation de privilège à l'inscription**.

**3.1 — Voir le colis d'un autre (référence directe non contrôlée).**
Mettez un article dans votre panier. Trouvez **où, côté client, le navigateur stocke l'identifiant
de votre panier**. **Modifiez-le**, rechargez la page panier. Que voyez-vous ?
Qu'est-ce que le serveur **aurait dû vérifier à chaque requête** ?

**3.2 — Atteindre la zone d'administration (navigation forcée).**
En tant que **simple client**, essayez d'atteindre **directement** la **section d'administration**
du portail. Son adresse n'apparaît pas dans le menu client — mais **« non affiché » ne veut pas dire
« protégé »**. Y arrivez-vous ? Qu'est-ce qui est réellement filtré, et qu'est-ce qui ne l'est que
parce que le lien était caché ?
Quelle est la différence entre **cacher** une fonction et la **protéger** ? Où doit se faire le
contrôle ?

**3.3 — Se fabriquer un compte admin (recopie de champ non maîtrisée).**
Interceptez **votre propre inscription** et **ajoutez au corps de la requête un champ** qui vous
attribue un **rôle élevé** que le serveur n'aurait pas dû accepter. Connectez-vous ensuite avec ce
compte : est-il **admin** ?
Pourquoi le serveur n'aurait-il **pas dû** recopier un champ venu du client ?

**Dans la fiche (mission 3) :** pour **chaque** faille — la **preuve en texte** (la valeur ou la
requête **modifiée**, copiée-collée, *pas* une capture) **et le résultat**, puis les 4 questions.
Dégagez enfin, en une phrase, la différence entre **authentification** (prouver qui on est) et
**autorisation** (ce qu'on a le droit de faire).

> *Flag code éventuel : optionnel.* Travaillez bien sur la cible **`ctf`** (`:3001`).

---

## Bonus — QCM théorique (facultatif) · ~6 min · +2 max

Court, sur la matière des trois missions.

### Questions à choix multiple (une seule bonne réponse)

**Q1.** Laquelle de ces démarches interroge directement les systèmes de la cible (et risque donc
d'être tracée) ?
- A. La reconnaissance passive
- B. La reconnaissance active
- C. Les deux, à parts égales
- D. Aucune des deux

**Q2.** Vous trouvez une chaîne encodée en base64. Qu'est-ce que cela garantit sur la
confidentialité du message ?
- A. Rien : le base64 est réversible par n'importe qui
- B. Le message est chiffré ; il faut une clé pour le lire
- C. Seul l'auteur peut le relire
- D. Le message est signé, donc protégé

**Q3.** Un partage de fichiers se laisse lire « en invité ». Quelle est la condition
d'accès ?
- A. Un compte du domaine est nécessaire
- B. Aucune authentification : accès anonyme
- C. Il faut un mot de passe partagé
- D. Il faut être physiquement sur la console du serveur

**Q4.** Un pare-feu en default-deny. Que devient un service non listé dans l'allowlist ?
- A. Il est autorisé par défaut
- B. Il est autorisé, mais en lecture seule
- C. Il est bloqué
- D. Il est autorisé après un simple avertissement

### Questions ouvertes (deux-trois phrases)

**Q5.** Une bannière annonce Apache 2.4.49. Est-ce que cela prouve que le serveur est
exploitable ? Justifiez.

**Q6.** Qu'est-ce qu'une IDOR, et que le serveur aurait-il dû vérifier à chaque requête pour
l'empêcher ?

---

## Barème (sur 20)

| Partie | Points |
|---|---|
| Mission 1 — OSINT & métadonnées | 6 |
| Mission 2 — reconnaissance active + faiblesse connue | 8 |
| Mission 3 — contrôle d'accès web | 6 |
| QCM (bonus) | +2 max |

Dans chaque mission, l'essentiel des points va à l'explication (preuve, condition d'accès,
risque, défense), pas au flag. Le détail du barème est dans le corrigé.
