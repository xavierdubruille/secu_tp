# Projets : examens conçus par la classe

Pour le projet, chaque groupe a conçu un examen de 2 h sans Internet, avec son environnement et son corrigé. Voici sept des meilleurs, à jouer pour réviser.

Chaque projet existe en deux versions : un dossier A à G, anonyme (lettres tirées au hasard, A ne veut pas dire « le meilleur »), et un dossier au nom de ses auteurs, tel qu'il a été remis sur Moodle. Le tableau en bas de page fait le lien.

Mon conseil : lisez l'énoncé, jouez l'examen en 2 h chrono, puis comparez avec le corrigé. Plusieurs examens réutilisent les cibles des TP. Lancez-les depuis les dossiers des TP de ce dépôt.

| Dossier | Scénario | Séances | Lancer | Corrigé |
|---|---|---|---|---|
| [`A/`](A/) | Audit d'une entreprise (ACME) | TP1 (QCM), TP2, TP3, TP4 | `cd environnement && docker compose up -d --build` | non fourni |
| [`B/`](B/) | Société de livraison à vélo (VéloColis) | TP1, TP2, TP5 | `cd cible-osint && docker compose up -d`. Missions 2 et 3 : labo du TP2 et Juice Shop | `examen-corrige.md` |
| [`C/`](C/) | Audit de NOVA, prévu comme test Moodle (questions à choix multiples) | TP1 à TP5, TP7 | Pas de Docker : `cd ressources && python3 application.py` (port 8765) | non fourni |
| [`D/`](D/) | Entreprise sur deux réseaux (DMZ et LAN), OSINT, réseau, web, captures | TP1 à TP4, TP5 en bonus | Lire `README.md`. Environ 2,4 Go d'images | `solution/corrige.md` |
| [`E/`](E/) | Audit réseau et web | TP2, TP4, TP5 | Pas de compose : les cibles sont celles du TP2 | dans le PDF |
| [`F/`](F/) | Intrusion chez MegaCorp, jusqu'à la défense | TP1 à TP6, TP7 en bonus | Seule la capture (`ressources/`) est fournie. Le reste se joue sur papier ou avec les labos des TP | `sources/corrige.md` et PDF |
| [`G/`](G/) | Brasserie « Le Houblon Fugitif » | TP1, TP2, TP4, TP5 | `docker compose up -d --build`, puis `bash verifier-examen.sh` | `CORRIGE.pdf` |

Deux remarques pratiques :

- **D** : lancez `make_session.sh` avec `--sans-clean`. Sans cette option, le script nettoie le dossier pour les candidats et efface le corrigé. Un `git restore .` le remet en place.
- Deux labos ne tournent pas en même temps s'ils prennent le même réseau ou le même port. Avant d'en lancer un autre, arrêtez le précédent avec `docker compose down`.

## Les auteurs

| Dossier original | Auteurs | Version anonyme |
|---|---|---|
| [`Gay-Vergauwen/`](Gay-Vergauwen/) | Edward Gay, Sean Vergauwen | [`B/`](B/) |
| [`Grolaux/`](Grolaux/) | Baptiste Grolaux | [`D/`](D/) |
| [`Kockerols/`](Kockerols/) | Gildas Kockerols | [`C/`](C/) |
| [`NgassamTchoupo-Somers/`](NgassamTchoupo-Somers/) | Paule Ngassam Tchoupo, Victor Somers | [`A/`](A/) |
| [`Roger-Carlier/`](Roger-Carlier/) | Louis Roger, Sébastien Carlier | [`G/`](G/) |
| [`Schraepen/`](Schraepen/) | Baptiste Schraepen | [`E/`](E/) |
| [`Vanroy-Ducamp/`](Vanroy-Ducamp/) | Théo Vanroy, Diego Ducamp | [`F/`](F/) |

Merci à eux.

## Les autres projets

Les autres groupes ont aussi conçu un examen. Voici leurs remises, telles que déposées sur Moodle (zip original, non relu ni corrigé par moi).

| Dossier | Auteurs |
|---|---|
| [`Charlier-Schweicher/`](Charlier-Schweicher/) | Thomas Charlier, Cyril Schweicher |
| [`Gokalp/`](Gokalp/) | Daniel Gokalp |
| [`Hasanov-Peeters/`](Hasanov-Peeters/) | Mustafa Hasanov, Arnaud Peeters |
| [`MunguiaCoca/`](MunguiaCoca/) | Gaspard Munguia Coca |
| [`Scherlippens-Lelievre/`](Scherlippens-Lelievre/) | Ethan Scherlippens, Léo Lelievre |
| [`Stevant-Ketels/`](Stevant-Ketels/) | William Stevant, Noah Ketels |
| [`Valcke/`](Valcke/) | Tristan Valcke |

Une erreur, un fichier qui ne démarre pas ? Dites-le dans [`retours/`](../retours/).
