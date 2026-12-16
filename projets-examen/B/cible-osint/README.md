# Cible OSINT — VéloColis (mission 1 de l'examen)

Petite cible d'exercice pour la **mission 1** (OSINT & métadonnées) : le site public d'une
entreprise **fictive**, VéloColis, avec quelques fichiers « publiés » qui en disent trop.
Tout est faux (entreprise, personnes, données) : c'est un exercice pédagogique.

## Lancer la cible

Dans la VM Kali, depuis ce dossier :

```bash
docker compose up -d        # (ou docker-compose up -d)
```

Puis ouvrir **http://localhost:8080**. Pour arrêter : `docker compose down`.

> **Image nécessaire** : `nginx:alpine`. Elle doit être **préchargée** dans la VM
> d'examen (comme les autres images du cours), puisque l'examen est **sans Internet**.
> On la précharge une fois, avec réseau : `docker pull nginx:alpine`.

### Solution de secours (sans Docker)
`nginx:alpine` indisponible ? Le site est 100&nbsp;% statique, on peut le servir avec Python
(déjà présent sur Kali) :

```bash
python3 -m http.server 8080 --directory site
```

## Attention au port 8080
La **mission 2** (serveur Apache `apache-cve`) écoute aussi sur **8080**. On lance **une
cible à la fois** : `docker compose down` ici avant de démarrer celle de la mission 2.

## Contenu (sans spoiler)
Un site de quelques pages et un dossier `site/files/` avec des documents publics. Le but de
la mission est d'en extraire ce qui ne devrait pas être public. Le **solutionnaire complet**
(ce qui est caché, où, et les flags) est dans `../examen-corrige.md` — à ne pas lire avant
d'avoir cherché.

## Arborescence
```
cible-osint/
├── docker-compose.yml
├── README.md
└── site/
    ├── index.html  equipe.html  actus.html  contact.html  mentions-legales.html
    ├── style.css   robots.txt
    ├── img/        (photo publiée)
    ├── files/      (flyer PDF, plan PNG, QR PNG)
    ├── interne/    (dossier « oublié »)
    └── vc-admin/   (page de staging)
```
