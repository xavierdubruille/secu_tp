"""Construit exam.db — données fictives de la Brasserie « Le Houblon Fugitif »."""
import sqlite3
import hashlib
import os

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exam.db")


def md5(s):
    return hashlib.md5(s.encode()).hexdigest()


def main():
    if os.path.exists(DB):
        os.remove(DB)
    c = sqlite3.connect(DB)
    # Annuaire public (cible de la SQLi UNION bonus : 3 colonnes)
    c.execute("CREATE TABLE employes (nom TEXT, poste TEXT, email TEXT)")
    c.executemany("INSERT INTO employes VALUES (?,?,?)", [
        ("Margaux Declerck", "Gérante", "m.declerck@houblon-fugitif.be"),
        ("Thomas Vranckx", "Comptable", "t.vranckx@houblon-fugitif.be"),
        ("Nicolas Pauwels", "Maître brasseur", "n.pauwels@houblon-fugitif.be"),
    ])
    # Comptes. 1re ligne = employé -> c'est elle que renvoie le bypass SQL.
    c.execute("CREATE TABLE users (email TEXT, password_md5 TEXT, role TEXT, commande_id INTEGER)")
    c.executemany("INSERT INTO users VALUES (?,?,?,?)", [
        # mot de passe faible dans rockyou -> cassable en secondes avec john (bonus)
        ("t.vranckx@houblon-fugitif.be", md5("monkey"), "employe", 1042),
        # gérante : mot de passe fort, NON cassable -> force le chemin IDOR/route admin
        ("m.declerck@houblon-fugitif.be", md5("Zx9!vQ2m#Lp7&Rt4"), "admin", 1041),
    ])
    # Commandes de fûts (cible de l'IDOR : aucune vérification de propriété)
    c.execute("CREATE TABLE commandes (id INTEGER PRIMARY KEY, bar TEXT, "
              "montant TEXT, note TEXT)")
    c.executemany("INSERT INTO commandes VALUES (?,?,?,?)", [
        (1042, "Café du Marché", "6 fûts — 540,00 EUR", "Votre commande mensuelle."),
        (1041, "Le Tipsy Toad", "20 fûts — 1 620,00 EUR (remise VIP -25%)",
         "HOUBLON{commande_d_un_autre_bar}"),
    ])
    c.commit()
    c.close()
    print("exam.db créé :", DB)


if __name__ == "__main__":
    main()
