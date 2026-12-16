# Projet — Conception de l'examen de sécurité « Audit ACME »

Examen pratique **2 h, hors-ligne**, couvrant **4 séances de TP** (TP1 à TP4).

## Comment lire ce dossier (ordre imposé par la consigne)

1. **`ACME-examen_environnement.md`** — *le travail commence ici* :
   - § 1 : liste des **images Docker** et **programmes** installés dans la VM d'examen ;
   - § 2 : liste des **sites/destinations autorisés** à traverser le pare-feu (le reste bloqué par défaut) ;
   - § 3-5 : lancement des labos, placement des flags, check-list.
2. **`ACME-examen_enonce.md`** — le **sujet** remis à l'étudiant (QCM + 4 parties + synthèse défensive).
3. **Corrigé + grille /20** — document examinateur, **remis séparément à l'enseignant** (non publié ici).

## Correspondance avec la consigne

| Exigence de la consigne | Où c'est traité |
|---|---|
| Examen de 2 h | Budget détaillé dans l'énoncé (15 + 25 + 30 + 35 + 5 = 110 min, 10 min de marge) |
| Sans accès Internet | Pare-feu *Deny by Default* + labos tout-en-local (environnement § 2) |
| Refléter les TP, ≥ 3 séances | Couvre **4 TP** : A=TP1, B=TP2, C=TP3, D=TP4 |
| QCM théoriques (optionnel) | Partie A (4 questions justifiées) |
| Se baser sur des ressources existantes | Labos maison inspirés de SEED (TP3) et Juice Shop (TP4), et des techniques vues en TP |
| **Commencer par** images Docker/programmes | `environnement.md` § 1 |
| **Commencer par** sites autorisés au pare-feu | `environnement.md` § 2 |

## Couverture pédagogique

| Partie | TP | Compétence testée | Pilier CIA |
|---|---|---|---|
| A — QCM | TP1 (+transversal) | Concepts : encodage vs chiffrement, HTTPS vs métadonnées, SQLi vs XSS, CIA | — |
| B — Reconnaissance | TP2 | `nmap`, cartographie de services, surface d'attaque | — |
| C — MITM Telnet | TP3 | ARP poisoning + capture Wireshark d'un flux en clair | **Confidentialité** |
| D — Web | TP4 | Injection SQL (login + UNION), XSS | **Intégrité** |
| Synthèse | transversal | Cause racine → parade → risque résiduel | — |

## Contenu du dépôt

- `ACME-examen_environnement.md` — VM, images Docker, pare-feu, lancement (flags masqués `ACME{...}`).
- `ACME-examen_enonce.md` / `.pdf` — le sujet remis à l'étudiant.
- `environnement/` — `docker-compose.yml` et Dockerfiles des labos (`cd environnement && docker compose up -d --build`).

> Le corrigé et le barème ne sont pas publiés : le dépôt est public et l'examen blanc est
> passé par un autre groupe. Ils sont remis directement à l'enseignant.
