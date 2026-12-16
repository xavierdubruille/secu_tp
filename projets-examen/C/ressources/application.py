#!/usr/bin/env python3
"""Mini-laboratoire pédagogique, données fictives, uniquement sur loopback."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import urlsplit

BASKETS = {101: {'id': 101, 'client': 'Alice Test', 'articles': ['Clavier'], 'total': 39},
           102: {'id': 102, 'client': 'Benoit Test', 'articles': ['Souris', 'Cable'], 'total': 25}}
SESSION_USER = 'Alice Test'  # Session simulée, aucune authentification réelle.

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == '/':
            self.reply(200, '<!doctype html><html lang="fr"><meta charset="utf-8"><title>NOVA - labo</title><h1>NOVA - boutique de test</h1><p>Session de test : Alice Test</p><p><a href="/api/paniers/101">Afficher mon panier</a></p><p>Application locale, données fictives.</p></html>', 'text/html; charset=utf-8')
        elif path.startswith('/api/paniers/'):
            try:
                ident = int(path.rsplit('/', 1)[1])
            except ValueError:
                self.reply(400, {'erreur': 'Identifiant invalide'})
                return
            basket = BASKETS.get(ident)
            if basket is None:
                self.reply(404, {'erreur': 'Panier inconnu'})
            else:
                self.reply(200, basket)
        else:
            self.reply(404, {'erreur': 'Route inconnue'})

    def reply(self, status, data, kind='application/json; charset=utf-8'):
        body = (json.dumps(data, ensure_ascii=False) if isinstance(data, dict) else data).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    print('Labo NOVA : http://127.0.0.1:8765 (Ctrl+C pour arrêter)', flush=True)
    HTTPServer(('127.0.0.1', 8765), Handler).serve_forever()
