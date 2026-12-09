
# TP7 · Défendre

## Ce que vous allez faire

Aujourd'hui vous passez de l'autre côté, en deux missions. D'abord, vous retrouvez ce qui s'est
passé dans une capture réseau, comme le ferait un défenseur. Ensuite, sur un incident réel, vous
choisissez les parades qui auraient arrêté l'attaque, et vous les comparez à l'analyse de MITRE.
Durée : environ 1 h. Après, reprenez ce que vous n'avez pas fini aux TP précédents.

## La question du jour

Toute l'année, vous avez attaqué. Qu'est-ce qui vous aurait arrêtés ?

## Cadre (comme d'habitude)

La capture est publique, publiée pour l'entraînement par Chris Sanders, auteur de *Practical Packet
Analysis* (github.com/chrissanders/packets) ; je l'ai renommée pour le TP. On lit, on n'attaque rien. Capturer le trafic d'un vrai réseau (votre stage, le Wi-Fi de
l'école) demande l'accord de qui en a la charge : une capture contient des données personnelles.

## Objectifs

À la fin, vous devez pouvoir :

1. placer une parade D3FEND face à une étape d'attaque décrite en ATT&CK, avec sa tactique et ce
   qu'elle casse ;
2. lire une capture réseau comme un défenseur : qui fait quoi, combien, avec la preuve ; et placer
   cette activité dans la bonne tactique ATT&CK, selon d'où elle part ;
3. expliquer comment D3FEND relie une attaque à ses parades, et en donner une limite ;
4. vérifier un fichier téléchargé par son empreinte SHA-256, et dire ce que ça prouve selon d'où vient
   l'empreinte.

## Démarrer

Sur le Windows de la salle, téléchargez la capture :

https://raw.githubusercontent.com/xavierdubruille/secu_tp/main/TP7-blueteam-detection-forensic/ressources/capture.pcapng

Avant de l'ouvrir, vérifiez son empreinte SHA-256 : dans PowerShell,
`Get-FileHash $HOME\Downloads\capture.pcapng` ; sous Linux, `sha256sum capture.pcapng` dans le
dossier du fichier. Vous devez obtenir (majuscules ou minuscules, c'est la même
valeur) :

```
3ef7a9011bcc2901080d3800d52fd5bb5cbcc1aeb8b5943bed3810868400aa58
```

Comparez les 64 caractères. L'auteur de la capture ne publie pas d'empreinte : celle-ci, je l'ai
calculée le 08/12. Elle prouve que vous avez le même fichier que moi, pas que c'est celui de
l'auteur.

Double-cliquez dessus : elle s'ouvre dans Wireshark. Si Wireshark refuse sur le Windows, faites la
même chose dans votre VM : `cd ~/secu_tp && git pull`, puis
`bash TP7-blueteam-detection-forensic/ressources/traces.sh` vérifie l'empreinte et donne la commande
pour ouvrir la capture.

## Mission 1 · Lisez une capture comme un défenseur

<!-- examen: E2, E4 -->

Vous êtes le défenseur. Voici une capture réseau : que s'y est-il passé ?

1. Quelles machines se parlent ? Laquelle a commencé ?
2. Que fait-elle ? Dites-le en une phrase, avec la preuve.
3. Combien de ports différents contacte-t-elle, et en combien de temps ?
4. Lesquels répondent ? Que veut dire chaque réponse ?
5. Côté ATT&CK : dans quelle tactique la rangez-vous ? Deux tactiques sont possibles pour ce genre
   d'action : laquelle ici, et pourquoi ?

> **Fini quand** vous pouvez dire ce qui s'est passé, avec la preuve et les chiffres, et sa tactique
> ATT&CK.

> Indice : Statistics > Conversations, puis Statistics > Endpoints. Regardez qui envoie, combien, et
> ce qui revient.

## D3FEND en bref

D3FEND (https://d3fend.mitre.org) est le pendant d'ATT&CK côté défense, publié lui aussi par MITRE :
la matrice des parades. Elle les range en sept tactiques :

| Tactique | L'idée |
|---|---|
| Model | savoir ce qu'on défend (l'inventaire) |
| Harden | rendre l'attaque plus dure, avant qu'elle arrive (la MFA, durcir le système) |
| Detect | voir l'attaque |
| Isolate | limiter ce qu'elle atteint |
| Deceive | tromper l'attaquant (un leurre) |
| Evict | mettre l'attaquant dehors |
| Restore | revenir à la normale |

Sur la page d'accueil, le champ **Offensive Lookup** (en haut à gauche) prend l'identifiant d'une
technique d'attaque (par exemple T1110) et ouvre la liste des parades que D3FEND lui relie. Dans la
matrice, la colonne Model est repliée : cliquez sur le « + » pour la déplier.

**À vous, sur votre scan (3 min, après ma présentation).** Dans Offensive Lookup, tapez la technique
ATT&CK de votre Q5. Que propose D3FEND ? Trouvez dans la matrice une parade qui l'aurait vu, et sa
tactique.

## Mission 2 · Choisissez les parades d'un incident réel

<!-- examen: E1, E3 -->

Mai 2021 : Colonial Pipeline, un des plus grands oléoducs de carburant des États-Unis, est touché
par le ransomware DarkSide. Les attaquants entrent par un compte VPN qui ne servait plus, avec un
mot de passe compromis, sans MFA. Ils chiffrent l'informatique de gestion. Par précaution,
l'entreprise arrête l'oléoduc cinq jours et paie une rançon d'environ 4,4 millions de dollars.

**Étape 1, avant d'ouvrir l'analyse de MITRE (15 min).** Avec la matrice D3FEND, proposez 4 parades qui
auraient arrêté ou ralenti l'attaque, dans au moins 3 tactiques différentes. Pour chacune : son nom,
sa tactique, et l'étape de l'attaque qu'elle casse.

**Étape 2.** Ouvrez https://d3fend.mitre.org/domain/ot/. En bas de la page, sous « Example
OT-focused D3FEND Graphs », cliquez sur « Colonial Pipeline Incident » : c'est l'analyse de MITRE,
sous forme de graphe. Fermez le panneau de présentation (la croix en haut à droite) et zoomez à la
molette. La légende au-dessus du graphe donne les couleurs : Attack en rose (les étapes de
l'attaque), Artifact en beige (les objets touchés), Countermeasure en bleu (les parades), Note en
jaune. Lesquelles de vos parades y sont ? Laquelle de MITRE vous a échappé ? Laquelle des vôtres n'y
est pas, et a-t-elle quand même du sens ?

> **Fini quand** vos 4 parades sont écrites, et que vous avez désigné celle qui, à elle seule, aurait
> bloqué l'entrée.

> Indice : partez de l'entrée. Qu'est-ce qui aurait rendu le mot de passe volé inutile ?

## Pour ceux qui ont fini

Même consigne sur NotPetya (2017), plus gros : sur la même page OT, à côté de Colonial,
« NotPetya Ransomware Attack ».

> **Fini quand** vous avez vos 4 parades et la comparaison avec MITRE.

Ensuite, reprenez un TP précédent.

## Remise Moodle et examen

Remettez votre étape 1 de la mission 2 : vos 4 parades (nom, tactique, étape cassée), et celle qui,
à elle seule, aurait bloqué l'entrée, avec une phrase pour dire pourquoi. Une explication, pas un
flag.

Pour l'examen, sur un cas fourni, savoir expliquer :

1. placer une parade **D3FEND** face à une étape d'attaque décrite en ATT&CK : sa **tactique**, et ce
   qu'elle casse ;
2. lire une **capture réseau** comme un défenseur : qui fait quoi, combien, avec la preuve (ce qui
   part, ce qui revient) ; et placer cette activité dans la bonne **tactique ATT&CK**, selon d'où elle
   part ;
3. comment D3FEND relie une attaque à ses parades (par les **artefacts** : un compte, un fichier, du
   trafic), et une **limite** : une technique sans parade, un lien automatique qui rate l'essentiel,
   aucune priorité entre les parades ;
4. vérifier un fichier par son **empreinte** SHA-256 (comparer les 64 caractères ; un seul bit change
   et tout change), et dire ce que ça prouve : le même fichier que celui qui a servi au calcul ; qu'il
   vient de l'auteur seulement si l'empreinte vient de l'auteur, par un autre canal, idéalement signée.

Pas à apprendre par cœur : les identifiants (D3-..., T...), les noms des quelque 270 techniques de
D3FEND (les 7 tactiques suffisent), la syntaxe des filtres Wireshark et des commandes d'empreinte, les
valeurs lues dans la capture, les empreintes.
