#!/usr/bin/env python3
"""Genera le pagine del sito "IA e Didattica".

Uso:  python3 _sorgente/genera.py
I testi stanno tutti in contenuti.py. Aspetto: assets/sito.css. Animazioni: assets/sito.js.
Non servono librerie. Le pagine prodotte si aprono anche dal disco, senza server.
"""
import html, pathlib, posixpath, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from contenuti import PAGINE, RINVII, EMAIL, SITO

RADICE = pathlib.Path(__file__).resolve().parent.parent
MENU = [("/didattica-con-ia/", "Didattica con l’IA"), ("/applicazioni/", "Applicazioni"),
        ("/didattica-dell-ia/", "Didattica dell’IA"), ("/didabot/", "DidaBot"), ("/progetti/", "Progetti"),
        ("/chi-sono/", "Chi sono"), ("/contatti/", "Contatti")]


def relativi(testo, percorso):
    """Trasforma /didabot/#x in ../didabot/index.html#x, cosi' il sito funziona ovunque lo si copi."""
    qui = percorso.strip("/") or "."
    def cambia(m):
        attributo, via = m.groups()
        via, _, ancora = via.partition("#")
        if via.endswith("/"):
            via += "index.html"
        rel = posixpath.relpath(via.strip("/"), qui)
        if via == percorso + "index.html" and ancora:
            rel = ""
        return f'{attributo}="{rel}{"#" + ancora if ancora else ""}"'
    return re.sub(r'(href|src)="(/[^"/][^"]*|/)"', cambia, testo)


def etichette(testo):
    """Copia le intestazioni di colonna in ogni cella: sul telefono le tabelle diventano elenchi."""
    def tabella(m):
        t = m.group(0)
        testa, corpo = t.split("</thead>")
        nomi = [re.sub("<[^>]+>", "", c) for c in re.findall(r"<t[hd][^>]*>.*?</t[hd]>", testa)]
        def riga(r):
            i = iter(nomi[1:])
            return re.sub(r"<td(?P<a>[^>]*)>", lambda c: c[0] if c["a"] else f'<td data-e="{next(i)}">', r.group(0))
        return testa + "</thead>" + re.sub(r"<tr>.*?</tr>", riga, corpo, flags=re.S)
    return re.sub(r"<table>.*?</table>", tabella, testo, flags=re.S)


def testata(p):
    voci = "".join(
        f'<a class="{p2.strip("/").replace("didattica-", "")}" href="{p2}"'
        f'{" aria-current=page" if p["via"].startswith(p2) else ""}>{n}</a>' for p2, n in MENU)
    return f'''<a class="vai" href="#contenuto">Vai al contenuto</a>
<header class="testata"><div class="dentro">
<a class="marchio" href="/"><img src="/assets/img/icona.png" alt="" width="42" height="42"><span>IA e Didattica<small>Edoardo Salza</small></span></a>
<button class="apri" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
<nav class="menu" id="menu" aria-label="Principale">{voci}</nav>
</div></header>'''


PIEDE = f'''<footer class="piede"><div class="dentro">
<p>© 2025-2026 Edoardo Salza. Il sito presenta i lavori dell’autore. Il codice, i prompt e i materiali sono protetti dalle rispettive licenze.</p>
<nav aria-label="Piè di pagina"><a href="/didabot/scuole/">Per le scuole</a><a href="/ebook/">Ebook</a><a href="/privacy/">Privacy</a><a href="mailto:{EMAIL}">{EMAIL}</a></nav>
</div></footer>'''


def pagina(p, dalla_radice=False):
    titolo = p["titolo"] if p["via"] == "/" else f'{p["titolo"]} · IA e Didattica'
    d = html.escape(p["descrizione"], quote=True)
    t = f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titolo}</title>
<meta name="description" content="{d}">
<meta property="og:title" content="{titolo}"><meta property="og:description" content="{d}"><meta property="og:type" content="website"><meta property="og:locale" content="it_IT">
<link rel="canonical" href="{SITO}{p["via"]}">
<link rel="icon" href="/assets/img/icona.png">

<link rel="stylesheet" href="/assets/sito.css">
<script src="/assets/sito.js" defer></script>
</head>
<body class="{p["sezione"]}">
{testata(p)}
<main id="contenuto">{etichette(p["corpo"])}</main>
{PIEDE}
</body>
</html>
'''
    return t if dalla_radice else relativi(t, p["via"])


def scrivi(via, testo):
    f = RADICE / via.strip("/")
    f = f if via.endswith(".html") else f / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(testo, encoding="utf-8")


def main():
    for p in PAGINE:
        scrivi(p["via"], pagina(p))
    for da, a in RINVII.items():
        scrivi(da, relativi(f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><title>Pagina spostata</title><meta name="robots" content="noindex">
<link rel="canonical" href="{SITO}{a}"><meta http-equiv="refresh" content="0; url=@@"></head>
<body><p>Questa pagina si è spostata: <a href="{a}">continua qui</a>.</p></body></html>
''', da if da.endswith("/") else "/"))
        f = RADICE / da.strip("/")
        f = f / "index.html" if da.endswith("/") else f
        s = f.read_text(encoding="utf-8")
        f.write_text(s.replace("@@", re.search(r'<a href="([^"]+)"', s).group(1)), encoding="utf-8")
    nf = dict(via="/404.html", sezione="", titolo="Pagina non trovata", descrizione="Pagina non trovata",
              corpo='<div class="apertura pagina"><div class="dentro"><h1>Questa pagina non esiste</h1><p>L’indirizzo potrebbe essere cambiato con il nuovo sito. La navigazione può riprendere dal menu oppure dalla <a href="/">pagina iniziale</a>.</p></div></div>')
    # la pagina 404 puo' comparire a qualunque profondita': i collegamenti partono dalla radice
    scrivi("/404.html", pagina(nf, dalla_radice=True))
    (RADICE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{SITO}{p['via']}</loc></url>\n" for p in PAGINE) + "</urlset>\n", encoding="utf-8")
    print(len(PAGINE), "pagine e", len(RINVII), "rinvii")


if __name__ == "__main__":
    main()
