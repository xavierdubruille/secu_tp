"""
Portail pro de la Brasserie « Le Houblon Fugitif » — application VOLONTAIREMENT
VULNÉRABLE pour l'examen de Sécurité Réseau.
Cible de labo locale et isolée. Ne jamais déployer sur un vrai réseau.

Chaîne d'attaque prévue :
  TP1 OSINT    : / (vitrine) -> /robots.txt -> /interne/ (page cachée) -> image EXIF+zip caché
  TP2 scan     : service exposé sur un port inhabituel (voir docker-compose.yml)
  TP4 injection: /connexion (contournement d'auth) ; bonus UNION sur /recherche
  TP5 accès    : /api/commandes/<id> (IDOR) + /api/admin/console (contrôle de rôle manquant)
"""
import sqlite3
import os
from flask import (Flask, request, session, redirect, url_for,
                   render_template_string, jsonify, send_from_directory)

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(APP_DIR, "exam.db")

app = Flask(__name__)
app.secret_key = "houblon-labo-secret-non-sensible"  # labo uniquement
app.json.ensure_ascii = False  # JSON lisible (accents) au lieu de \uXXXX


def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# ---------------------------------------------------------------------------
# TP1 — OSINT : vitrine publique, robots.txt, page cachée
# ---------------------------------------------------------------------------

PAGE = """<!doctype html><html lang=fr><head><meta charset=utf-8>
<title>Le Houblon Fugitif — {{ titre }}</title>
<style>body{font-family:system-ui,sans-serif;max-width:820px;margin:2rem auto;padding:0 1rem;color:#2a1a0a;background:#fdf8f0}
nav a{margin-right:1rem}header{border-bottom:3px solid #b8860b;padding-bottom:.5rem}
h1{color:#8a5a00}.card{border:1px solid #e0cda0;border-radius:8px;padding:1rem;margin:1rem 0;background:#fffdf7}
code{background:#f1e6cc;padding:.1rem .3rem;border-radius:3px}
input{padding:.4rem;width:60%}button{padding:.4rem .8rem;background:#b8860b;color:#fff;border:0;border-radius:4px}</style></head>
<body><header><h1>🍺 Brasserie « Le Houblon Fugitif »</h1>
<nav><a href="/">Accueil</a><a href="/recherche">Annuaire</a><a href="/connexion">Espace pro (bars)</a></nav>
</header>{{ corps|safe }}</body></html>"""


@app.route("/")
def accueil():
    corps = """
    <p>Micro-brasserie artisanale. Nous livrons nos fûts aux cafés et bars de la région.</p>
    <div class=card><h2>L'équipe</h2>
    <ul>
      <li>Margaux Declerck — Gérante — <code>m.declerck@houblon-fugitif.be</code></li>
      <li>Thomas Vranckx — Comptable (commandes & tarifs) — <code>t.vranckx@houblon-fugitif.be</code></li>
      <li>Nicolas Pauwels — Maître brasseur — <code>n.pauwels@houblon-fugitif.be</code></li>
    </ul>
    <p>Format des adresses : <code>initiale-prénom . nom @houblon-fugitif.be</code></p></div>
    <div class=card><h2>Espace pro</h2><p>Les bars clients passent commande de fûts via
    l'« Espace pro ». Nos cuves et notre équipe sont présentées sur notre portail.</p></div>
    """
    return render_template_string(PAGE, titre="Accueil", corps=corps)


@app.route("/robots.txt")
def robots():
    # Fuite classique : on « cache » une zone en la mettant dans robots.txt.
    return ("User-agent: *\nDisallow: /interne/\nDisallow: /api/\n",
            200, {"Content-Type": "text/plain"})


@app.route("/interne/")
def interne():
    # Page non liée au menu, « découvrable » seulement via robots.txt.
    corps = """
    <div class=card><h2>Interne — la salle des cuves</h2>
    <p>Photo de l'équipe devant les cuves (ne pas diffuser à l'extérieur) :</p>
    <p><img src="/static/cuves.jpg" alt="cuves du Houblon Fugitif" width="420"></p>
    <p><a href="/static/cuves.jpg">Télécharger la photo originale</a></p>
    <p><small>Flag OSINT : <code>HOUBLON{photo_des_cuves_via_robots}</code></small></p>
    </div>"""
    return render_template_string(PAGE, titre="Interne", corps=corps)


@app.route("/static/<path:f>")
def static_file(f):
    return send_from_directory(os.path.join(APP_DIR, "static"), f)


# ---------------------------------------------------------------------------
# TP4 (bonus) — Injection SQL UNION dans l'annuaire
# ---------------------------------------------------------------------------

@app.route("/recherche")
def recherche():
    q = request.args.get("q", "")
    resultats, erreur, sql = [], None, None
    if q:
        # VULNÉRABLE : la saisie est collée directement dans la requête.
        # 3 colonnes renvoyées -> UNION SELECT possible.
        sql = ("SELECT nom, poste, email FROM employes "
               "WHERE nom LIKE '%" + q + "%'")
        try:
            cur = db().execute(sql)
            resultats = [tuple(r) for r in cur.fetchall()]
        except Exception as e:
            erreur = str(e)  # message d'erreur bavard (aide l'attaquant)
    corps = """
    <div class=card><h2>Annuaire de la brasserie</h2>
    <form method=get><input name=q placeholder="nom d'un collègue" value="{{ q }}">
    <button>Chercher</button></form>
    {% if erreur %}<p style="color:#c00">Erreur SQL : {{ erreur }}</p>{% endif %}
    {% if sql %}<p><small>Requête : <code>{{ sql }}</code></small></p>{% endif %}
    {% if resultats %}<table border=1 cellpadding=6>
    <tr><th>Nom</th><th>Poste</th><th>E-mail</th></tr>
    {% for r in resultats %}<tr><td>{{ r[0] }}</td><td>{{ r[1] }}</td><td>{{ r[2] }}</td></tr>{% endfor %}
    </table>{% endif %}</div>"""
    return render_template_string(PAGE, titre="Annuaire",
                                  corps=render_template_string(
                                      corps, q=q, erreur=erreur, sql=sql,
                                      resultats=resultats))


# ---------------------------------------------------------------------------
# TP4 — Injection SQL : contournement d'authentification (/connexion)
# ---------------------------------------------------------------------------

@app.route("/connexion", methods=["GET", "POST"])
def connexion():
    msg = None
    if request.method == "POST":
        email = request.form.get("email", "")
        pw = request.form.get("motdepasse", "")
        import hashlib
        h = hashlib.md5(pw.encode()).hexdigest()
        # VULNÉRABLE : email et hash collés directement dans la requête.
        # SQLi la plus simple -> contournement d'authentification :
        #   email = ' OR '1'='1' --        (mot de passe quelconque)
        # La 1re ligne de la table (t.vranckx, employé) est renvoyée.
        sql = ("SELECT email, role, commande_id FROM users "
               "WHERE email='" + email + "' AND password_md5='" + h + "'")
        row = None
        try:
            row = db().execute(sql).fetchone()
        except Exception as e:
            msg = "Erreur SQL : " + str(e)
        if row:
            session["email"] = row["email"]
            session["role"] = row["role"]
            session["commande_id"] = row["commande_id"]
            return redirect(url_for("espace"))
        if not msg:
            msg = "Identifiants invalides."
    corps = """
    <div class=card><h2>Espace pro — bars clients</h2>
    {% if msg %}<p style="color:#c00">{{ msg }}</p>{% endif %}
    <form method=post>
      <p>E-mail : <input name=email></p>
      <p>Mot de passe : <input name=motdepasse type=password></p>
      <button>Se connecter</button>
    </form></div>"""
    return render_template_string(PAGE, titre="Connexion",
                                  corps=render_template_string(corps, msg=msg))


@app.route("/espace")
def espace():
    if "email" not in session:
        return redirect(url_for("connexion"))
    # Indice vers la route admin « cachée » (commentaire visible dans le HTML).
    corps = """
    <div class=card><h2>Bonjour {{ email }}</h2>
    <p>Rôle : <code>{{ role }}</code></p>
    <p>Votre commande : <a href="/api/commandes/{{ cid }}">/api/commandes/{{ cid }}</a></p>
    <!-- TODO gérance : la console interne (recettes, marges) est sur /api/admin/console -->
    </div>"""
    return render_template_string(PAGE, titre="Espace",
                                  corps=render_template_string(
                                      corps, email=session["email"],
                                      role=session["role"],
                                      cid=session.get("commande_id")))


# ---------------------------------------------------------------------------
# TP5 — Contrôle d'accès
# ---------------------------------------------------------------------------

@app.route("/api/commandes/<int:cid>")
def commande(cid):
    # IDOR : on vérifie qu'on est connecté, jamais que la commande est la nôtre.
    if "email" not in session:
        return jsonify({"erreur": "connexion requise"}), 401
    cur = db().execute("SELECT * FROM commandes WHERE id=?", (cid,))
    row = cur.fetchone()
    if not row:
        return jsonify({"erreur": "introuvable"}), 404
    return jsonify(dict(row))


@app.route("/api/admin/console")
def admin_console():
    # Contrôle de privilège MANQUANT : connexion exigée, mais pas le rôle admin.
    if "email" not in session:
        return jsonify({"erreur": "connexion requise"}), 401
    cur = db().execute("SELECT email, role, password_md5 FROM users")
    users = [dict(r) for r in cur.fetchall()]
    return jsonify({
        "flag": "HOUBLON{recette_et_marges_exposees}",
        "recette_signature": "Malt Pilsner 70% + Munich 30%, houblon Cascade, garde 3 semaines",
        "marge_reelle_pct": 62,
        "compte_service": {"user": "svc-livraison", "motdepasse": "Livraison#2024!"},
        "comptes": users,
    })


if __name__ == "__main__":
    # Port volontairement atypique : un scan par défaut (top-1000) le rate,
    # il faut élargir le scan (ex. -p1-1000 ou -p-).
    app.run(host="0.0.0.0", port=850)
