# Examen Sécurité Réseau — cible `houblon-portal`

Cible d'examen **locale, isolée et volontairement vulnérable** pour un examen de
2 h sans accès à Internet. Thème : le portail pro de la **Brasserie « Le Houblon
Fugitif »**. Couvre les TP1 (OSINT/stégano), TP2 (scan), TP4 (injection SQL) et
TP5 (contrôle d'accès). QCM théorique pour TP1/TP3.

## Contenu

```
examen/
├── ENONCE.pdf           # sujet distribué aux étudiants
├── CORRIGE.pdf          # solution complète avec captures (correcteur — NE PAS distribuer)
├── docker-compose.yml   # lance la cible
├── verifier-examen.sh   # vérifie que la cible est prête et exploitable
└── web/                 # l'application Flask vulnérable
    ├── app.py           # routes + failles (SQLi, IDOR, console admin)
    ├── seed.py          # base SQLite (comptes, commandes, flags)
    ├── prepare_static.py# fabrique l'image des cuves (EXIF GPS + zip caché)
    ├── Dockerfile
    └── requirements.txt
```

## Lancer

```bash
cd examen
docker compose up -d
docker ps                       # houblon-portal doit être "Up"
```

- Depuis l'hôte (navigateur) : <http://localhost:985>
- Depuis la VM Kali (comme à l'examen) : cible `172.30.0.10`, service sur le
  port **850** (atypique : un scan par défaut le rate).

## Vérifier

```bash
bash verifier-examen.sh         # rejoue toute la chaîne et confirme les flags
```

## Réinitialiser (entre deux candidats)

```bash
docker compose down && docker compose up -d --build
```

La base et l'image sont reconstruites au build : chaque lancement repart propre.

## Résumé de la chaîne

| Mission | TP | Faille |
|---|---|---|
| 1 | TP2 | service sur port atypique (850) → élargir le scan |
| 2 | TP1 | robots.txt → `/interne/` → image des cuves : GPS EXIF + zip caché |
| 3 | TP4 | SQLi — contournement d'auth (`' OR '1'='1' --`) → session comptable |
| 4 | TP5 | IDOR (commande d'un autre bar) + console admin sans contrôle de rôle |

> Variante avancée (bonus) : SQLi UNION sur `/recherche` + crack d'un hash MD5.
