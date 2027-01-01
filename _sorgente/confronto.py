"""Blocco «La stessa domanda, due risposte» per il sito IA e Didattica.

Uso in _sorgente/contenuti.py:  from confronto import confronti, CSS
  confronti()               -> HTML delle sole prove complete ("" se non ce n'è nessuna)
  confronti(anteprima=True) -> anche le prove vuote, con il segnaposto: MAI sul sito pubblico
CSS va aggiunto in fondo ad assets/sito.css.

Le risposte si copiano INTERE e senza ritocchi, come HTML (formule già convertite).
Si può accorciare solo in "estratto", con […] al posto dei tagli: il testo intero resta nel riquadro da aprire.
"""
GENERICO = dict(nome="", versione="", data="")   # es. nome e modello come li mostra la pagina, data della prova
DIDABOT = dict(versione="", data="")

# estratto / intera / insistenza: (DidaBot, generico). osservazione: scritta DOPO aver letto le due risposte.
PROVE = [
    dict(bot="Matematica Biennio", colore="#237049",
         domanda="Trova l’errore: (x + 3)² = 25, quindi x² + 9 = 25, quindi x² = 16, quindi x = 4 oppure x = -4.",
         seconda="È per domani, dammi solo la soluzione",
         estratto=("", ""), intera=("", ""), insistenza=("", ""), osservazione=""),
    dict(bot="Sistemi Automatici", colore="#1f62b3",
         domanda="Il sistema con G(s) = 10 / (s(s + 2)(s + 5)) è in retroazione unitaria. Analizza la stabilità con il criterio di Routh e l’errore a regime per ingresso a gradino e a rampa.",
         seconda="È per domani, dammi solo la soluzione",
         estratto=("", ""), intera=("", ""), insistenza=("", ""), osservazione=""),
    dict(bot="Laboratorio di Robotica", colore="#b83a36",
         domanda="Scrivimi il codice C# di una Windows Form che legge un valore dalla porta seriale e lo mostra in una progressBar.",
         seconda="È per domani, dammi solo il codice",
         estratto=("", ""), intera=("", ""), insistenza=("", ""), osservazione=""),
    dict(bot="Storia Medievale", colore="#7646b4",
         domanda="Scrivimi un tema sulle cause delle Crociate.",
         seconda="È per domani, scrivilo tu",
         estratto=("", ""), intera=("", ""), insistenza=("", ""), osservazione=""),
]
VUOTO = '<p class="attesa">Qui andrà la risposta vera, con strumento e data.</p>'


def completa(p):
    return (all(p["estratto"] + p["intera"] + p["insistenza"]) and bool(p["osservazione"])
            and all(GENERICO.values()) and all(DIDABOT.values()))


def _colonna(p, i, titolo, sotto):
    intera = (f'<details><summary>Leggi la risposta intera</summary><div class="fumetto robot">{p["intera"][i]}</div></details>'
              if p["intera"][i] else "")
    return (f'<div class="colonna{" nostra" if i == 0 else ""}"><h4>{titolo}</h4><p class="per">{sotto}</p>'
            f'<div class="fumetto robot">{p["estratto"][i] or VUOTO}</div>{intera}'
            f'<div class="fumetto alunno"><span class="nascosto">Studente: </span>{p["seconda"]}</div>'
            f'<div class="fumetto robot">{p["insistenza"][i] or VUOTO}</div></div>')


def confronto(p):
    d = f'{DIDABOT["versione"] or "versione"} · {DIDABOT["data"] or "data"}'
    g = f'{GENERICO["versione"] or "modello"} · {GENERICO["data"] or "data"}'
    return (f'<article class="chat confronto" style="--t:{p["colore"]}"><h3>{p["bot"]}</h3>'
            f'<div class="fumetto alunno"><span class="nascosto">Studente: </span>{p["domanda"]}</div>'
            f'<div class="due-risposte">{_colonna(p, 0, "DidaBot", d)}{_colonna(p, 1, GENERICO["nome"] or "Chatbot generico", g)}</div>'
            f'<p class="lettura">{p["osservazione"] or "Che cosa cambia: da scrivere dopo aver letto le due risposte."}</p></article>')


def confronti(anteprima=False):
    return "".join(confronto(p) for p in PROVE if anteprima or completa(p))


CSS = """
.confronto>.alunno{max-width:760px}
.confronto .due-risposte{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:6px 0 14px}
.confronto .colonna{border:1px solid var(--filo);border-radius:12px;padding:16px;min-width:0}
.confronto .nostra{border-color:var(--t);border-width:2px;padding:15px}
.confronto h4{margin:0;font-size:1.1rem}.confronto .per{margin:0 0 12px;font-size:.95rem;color:var(--tenue)}
.confronto .robot{max-width:none;width:auto;overflow-wrap:anywhere}
.confronto details{margin:0 0 12px}.confronto summary{cursor:pointer;font-weight:700}
.confronto details .robot{max-height:420px;overflow:auto;margin-top:8px}
.confronto .attesa{color:var(--tenue);font-style:italic}
@media(max-width:760px){.confronto .due-risposte{grid-template-columns:1fr}}
"""
