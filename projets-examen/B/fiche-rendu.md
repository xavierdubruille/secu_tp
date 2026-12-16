# Fiche de rendu — Examen pratique Sécurité des réseaux

> **Complétez ce fichier** (ou copiez-le). Remplacez chaque `_…_` et chaque cellule vide.
> **Ajoutez des lignes** aux tableaux si vous avez plus de trouvailles.
> **Preuves en texte** : collez les **lignes de sortie utiles** (dans un bloc ``` ``` ```) ou décrivez
> précisément. **Pas de capture d'écran.**
> Pour **chaque** constat, pensez aux **4 questions** : preuve · condition d'accès · risque · défense.

**Nom / prénom :** _…_   **Matricule :** _…_   **Date :** _…_

---

## Mission 1 — OSINT & métadonnées  (/6)

### 1.1 — La vitrine

| Personne | Rôle | Source (page) |
|---|---|---|
| _…_ | _…_ | _…_ |
| _…_ | _…_ | _…_ |

- **Format des adresses e-mail :** `_…_`  — **source (page) :** _…_

### 1.2 — Les métadonnées

**Fichier analysé n°1 — _… (nom du fichier)_**

| Champ | Valeur trouvée |
|---|---|
| Qui a produit le fichier | _…_ |
| Avec quel logiciel | _…_ |
| Quand | _…_ |
| Position GPS (si présente) | _…_ |

**Fichier analysé n°2 — _… (nom du fichier)_**

| Champ | Valeur trouvée |
|---|---|
| Qui a produit le fichier | _…_ |
| Avec quel logiciel | _…_ |
| Quand | _…_ |
| Position GPS (si présente) | _…_ |

- **Adresse du siège déduite du GPS** (une adresse, pas des coordonnées) : _…_

### 1.3 — Un fichier qui cache quelque chose

| Fichier | Vrai type (vérifié) | Ce qui était caché | Comment l'avez-vous révélé |
|---|---|---|---|
| _…_ | _…_ | _…_ | _…_ |
| _…_ | _…_ | _…_ | _…_ |

- **Ce qu'un fraudeur en apprendrait :** _…_

### 1.4 — En ligne (lecture seule)

- **Domaine public choisi :** _…_

| Sous-domaine | Pourquoi il intéresserait un attaquant |
|---|---|
| _…_ | _…_ |
| _…_ | _…_ |

### Synthèse mission 1 — tri et défense

| Constat | Publié volontairement / Fuite | Risque | Défense |
|---|---|---|---|
| _…_ | _…_ | _…_ | _…_ |
| _…_ | _…_ | _…_ | _…_ |

- **Au moins une défense sur les métadonnées :** _…_
- *(optionnel)* **Flags trouvés :** _…_

---

## Mission 2 — Infra interne  (/8)

### 2.1 — Cartographier (2 hôtes)

| Hôte | Port / proto | Service | Produit + version (ou « non identifié ») |
|---|---|---|---|
| _…_ | _…_ | _…_ | _…_ |
| _…_ | _…_ | _…_ | _…_ |

- **Ce qu'un scan par défaut ne teste pas :** _…_

### 2.2 — Service de partage (SMB)

| Partage | Lisible en invité ? (oui/non) | Information interne trouvée |
|---|---|---|
| _…_ | _…_ | _…_ |
| _…_ | _…_ | _…_ |

- **Condition d'accès** (invité / compte fourni) : _…_
- **Risque :** _…_
- **Défense :** _…_

### 2.3 — Version → faiblesse connue → preuve

- **Version annoncée (bannière) :** _…_

**Preuve (collez la sortie utile) :**
```
_…_
```

- **Pourquoi le ré-encodage d'un caractère contourne le filtre :** _…_
- **Impact réel** (ce qu'on obtient / ce qu'on n'obtient pas) : _…_
- **Correction :** _…_

---

## Mission 3 — Contrôle d'accès web  (/6)

### 3.1 — Voir le colis d'un autre

- **Où, côté client, est stocké l'identifiant du panier :** _…_
- **Valeur d'origine → valeur modifiée :** `_…_` → `_…_`
- **Résultat observé après rechargement :** _…_
- **Ce que le serveur aurait dû vérifier à chaque requête :** _…_
- **Risque :** _…_   **Défense :** _…_

### 3.2 — Atteindre la zone d'administration

- **Route atteinte (ce que vous avez tapé) :** _…_
- **Y êtes-vous arrivé ? Ce qui se charge / ce qui est refusé :** _…_
- **Différence entre « caché » et « protégé », et où doit se faire le contrôle :** _…_
- **Défense :** _…_

### 3.3 — Se fabriquer un compte admin

**Requête modifiée (collez le corps, avec le champ ajouté) :**
```
_…_
```

- **Résultat** (le compte est-il admin ? comment le savez-vous) : _…_
- **Pourquoi le serveur n'aurait pas dû recopier ce champ :** _…_
- **Défense :** _…_

### Transversal

- **Authentification vs autorisation** (une phrase) : _…_

---

## QCM (bonus, +2)

**Choix multiple** (entourez / indiquez une seule lettre) :

| Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|
| _…_ | _…_ | _…_ | _…_ |

**Questions ouvertes :**

- **Q5** (bannière Apache 2.4.49 : est-ce une preuve ? justifiez) : _…_
- **Q6** (qu'est-ce qu'une IDOR ; que vérifier à chaque requête) : _…_
