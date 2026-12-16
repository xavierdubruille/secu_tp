"""
ACME Intranet — portail web VOLONTAIREMENT vulnérable (usage examen/labo isolé).
Failles pédagogiques intégrées :
  - Contournement d'authentification par injection SQL (login)
  - Exfiltration de données par injection SQL UNION (recherche)
  - XSS stockée (livre d'or / feedback)
NE JAMAIS exposer hors d'un réseau de laboratoire isolé.
"""
import sqlite3
from flask import Flask, request, render_template_string, redirect, make_response

app = Flask(__name__)
DB = "/tmp/acme.db"

# ---------------------------------------------------------------- base de données
def init_db():
    c = sqlite3.connect(DB)
    c.executescript("""
    DROP TABLE IF EXISTS users; DROP TABLE IF EXISTS products;
    DROP TABLE IF EXISTS feedback; DROP TABLE IF EXISTS secrets;

    CREATE TABLE users(id INTEGER PRIMARY KEY, username TEXT, password TEXT,
                       email TEXT, role TEXT);
    INSERT INTO users(username,password,email,role) VALUES
      ('admin',  '5f4dcc3b5aa765d61d8327deb882cf99', 'admin@acme.local',  'admin'),
      ('p.martin','e10adc3949ba59abbe56e057f20f883e','p.martin@acme.local','user'),
      ('j.durand','25d55ad283aa400af464c76d713c07ad','j.durand@acme.local','user');

    CREATE TABLE products(id INTEGER PRIMARY KEY, name TEXT, category TEXT, price TEXT);
    INSERT INTO products(name,category,price) VALUES
      ('Routeur ACME-R1','Réseau','149'),
      ('Switch ACME-S8','Réseau','89'),
      ('Firewall ACME-FW','Sécurité','399'),
      ('Pack licence antivirus','Logiciel','59');

    CREATE TABLE feedback(id INTEGER PRIMARY KEY, author TEXT, message TEXT);
    INSERT INTO feedback(author,message) VALUES ('ACME','Bienvenue sur l''intranet.');

    CREATE TABLE secrets(id INTEGER PRIMARY KEY, label TEXT, value TEXT);
    INSERT INTO secrets(label,value) VALUES
      ('flag_data','ACME{UN10N_SQL1_D4T4_LE4K}');
    """)
    c.commit(); c.close()

# ---------------------------------------------------------------- gabarits
PAGE = """
<!doctype html><html lang=fr><head><meta charset=utf-8>
<title>ACME Intranet</title>
<style>body{font-family:system-ui;margin:2rem;max-width:780px}
nav a{margin-right:1rem}input{padding:.3rem}table{border-collapse:collapse}
td,th{border:1px solid #ccc;padding:.3rem .6rem}.box{background:#f4f4f6;padding:1rem;border-radius:8px}</style>
</head><body>
<h1>ACME Intranet</h1>
<nav><a href="/">Accueil</a><a href="/search">Catalogue</a><a href="/feedback">Livre d'or</a></nav><hr>
{{ body|safe }}
</body></html>
"""

def page(body):
    return render_template_string(PAGE, body=body)

# ---------------------------------------------------------------- accueil + login
@app.route("/")
def home():
    return page("""
    <h2>Connexion employé</h2>
    <form method=post action="/login" class=box>
      <p>Email : <input name=email></p>
      <p>Mot de passe : <input name=password type=password></p>
      <button>Se connecter</button>
    </form>""")

@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email", "")
    pwd   = request.form.get("password", "")
    # VULN : concaténation directe -> injection SQL ( ' OR 1=1-- )
    q = ("SELECT username, role FROM users "
         "WHERE email = '%s' AND password = '%s'" % (email, pwd))
    con = sqlite3.connect(DB)
    try:
        row = con.execute(q).fetchone()
    except Exception as e:
        return page("<p class=box>Erreur SQL : %s</p>" % e)
    finally:
        con.close()
    if row:
        user, role = row
        extra = ""
        if role == "admin":
            extra = ("<p class=box><b>Espace administrateur.</b><br>"
                     "Flag de contournement : <code>ACME{SQL1_4UTH_BYP4SS}</code></p>")
        resp = make_response(page(
            "<h2>Bienvenue, %s (%s)</h2>%s"
            "<p><a href='/search'>Accéder au catalogue</a></p>" % (user, role, extra)))
        resp.set_cookie("session_user", user)  # pas de HttpOnly : volable par XSS (pédagogique)
        return resp
    return page("<p class=box>Identifiants invalides.</p><a href='/'>Retour</a>")

# ---------------------------------------------------------------- recherche (UNION)
@app.route("/search")
def search():
    q = request.args.get("q", "")
    rows, err = [], None
    if q:
        # VULN : concaténation directe -> injection SQL UNION (3 colonnes affichées)
        sql = ("SELECT name, category, price FROM products "
               "WHERE name LIKE '%%%s%%'" % q)
        con = sqlite3.connect(DB)
        try:
            rows = con.execute(sql).fetchall()
        except Exception as e:
            err = str(e)
        finally:
            con.close()
    body = """<h2>Catalogue</h2>
    <form><input name=q placeholder="rechercher..." value="%s"><button>Chercher</button></form>""" % q
    if err:
        body += "<p class=box>Erreur SQL : %s</p>" % err
    if rows:
        body += "<table><tr><th>Nom</th><th>Catégorie</th><th>Prix</th></tr>"
        for r in rows:
            body += "<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (r[0], r[1], r[2])
        body += "</table>"
    return page(body)

# ---------------------------------------------------------------- livre d'or (XSS stockée)
@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    con = sqlite3.connect(DB)
    if request.method == "POST":
        author = request.form.get("author", "anonyme")
        msg    = request.form.get("message", "")
        con.execute("INSERT INTO feedback(author,message) VALUES(?,?)", (author, msg))
        con.commit()
        return redirect("/feedback")
    rows = con.execute("SELECT author, message FROM feedback").fetchall()
    con.close()
    body = """<h2>Livre d'or</h2>
    <form method=post class=box>
      <p>Nom : <input name=author></p>
      <p>Message : <input name=message size=40></p>
      <button>Publier</button>
    </form><hr>"""
    for a, m in rows:
        # VULN : message rendu SANS encodage -> XSS stockée
        body += "<p><b>%s</b> : %s</p>" % (a, m)
    return page(body)

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
