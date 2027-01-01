"""Testi e collegamenti del sito. Dopo una modifica: python3 _sorgente/genera.py

Per attivare il collegamento di un lavoro non ancora aperto a tutti basta cambiare
il suo stato da RICHIESTA ad APERTA: il pulsante compare da solo.
"""
import json, pathlib
from urllib.parse import quote
from confronto import confronti

EMAIL = "edoardo.salza@gmail.com"
EMAIL_PROVE = EMAIL   # indirizzo che riceve le richieste del pulsante «Richiedi una prova»
SITO = "https://ia.didabot.it"   # deve corrispondere al file CNAME
GH = "https://github.com/EdoardoSalza/"
ART = "https://claude.ai/artifact/"

APERTA, RICHIESTA, PREPARAZIONE = "aperta", "richiesta", "corso"
NOMI = {APERTA: "Aperta a tutti", RICHIESTA: "Su richiesta", PREPARAZIONE: "In preparazione"}

# Mettere True quando gli studenti (o i visitatori) possono davvero entrare nei bot
BOT_APERTI = False


def scheda(titolo, testo, per="", stato="", link="", voce="Apri", img="", alt="", gruppi="", bassa=False, altro=""):
    g = f' data-gruppi="{gruppi}"' if gruppi else ""
    s = f'<article class="scheda"{g}>'
    if img:
        s += f'<img src="/assets/img/{img}" alt="{alt}" loading="lazy"{" class=bassa" if bassa else ""}>'
    s += f"<h3>{titolo}</h3>"
    if per:
        s += f'<p class="per">{per}</p>'
    s += f"<p>{testo}</p>"
    giu = f'<span class="stato {stato}">{NOMI[stato]}</span>' if stato else ""
    if link and stato != RICHIESTA:
        giu += f'<a href="{link}">{voce}</a>'
    giu += altro
    return s + (f'<div class="giu">{giu}</div>' if giu else "") + "</article>"


def griglia(*s, due=False):
    forma = " due" if due else " quattro" if len(s) == 4 else ""
    return f'<div class="griglia{forma}">{"".join(s)}</div>'


def fascia(contenuto, ident="", chiara=False, classe=""):
    return f'<section class="fascia{" chiara" if chiara else ""} {classe}"{f" id={ident}" if ident else ""}><div class="dentro">{contenuto}</div></section>'


def apertura(emo, titolo, testo, salti=()):
    s = "".join(f'<li><a href="{a}">{n}</a></li>' for a, n in salti)
    return (f'<div class="apertura pagina"><div class="dentro"><h1><span class="emo" aria-hidden="true">{emo}</span>{titolo}</h1>'
            f'<p>{testo}</p>{f"<ul class=salti>{s}</ul>" if s else ""}</div></div>')


def chiusura(titolo, testo, link, voce):
    return f'<section class="chiusura"><div class="dentro"><div><h2>{titolo}</h2><p>{testo}</p></div><a class="bottone" href="{link}">{voce}</a></div></section>'


def elenco(gruppi, voci):
    return f'<ul class="elenco" data-gruppi="{gruppi}">' + "".join(f'<li><a href="{ART}{i}">{n}</a></li>' for n, i in voci) + "</ul>"


def repo(nome, testo=""):
    return f'<li><a href="{GH}{nome}">{nome}</a>{f": {testo}" if testo else ""}</li>'


# ------------------------------------------------------------------ dialoghi
def posta(oggetto, voce):
    return f'<a href="mailto:{EMAIL}?subject={oggetto.replace(" ", "%20")}">{voce}</a>'


def prova(nome="", classe="bottone"):
    """Pulsante «Richiedi una prova»: prepara un'email gia' impostata, che parte solo se chi scrive la invia."""
    oggetto = "Richiesta di prova: DidaBot" + (f" {nome}" if nome else "")
    testo = ("Nome e cognome:\r\nScuola e città:\r\nMateria e classi:\r\n" + ("" if nome else "Chatbot che vorrei provare:\r\n")
             + "Periodo in cui vorrei provarlo:\r\nAccount Google con cui entrerei:\r\n\r\nChe cosa vorrei farci:\r\n")
    return f'<a class="{classe}" href="mailto:{EMAIL_PROVE}?subject={quote(oggetto)}&amp;body={quote(testo)}">Richiedi una prova</a>'


def chat(nome, colore, domanda, risposta, lettura):
    return (f'<article class="chat" data-nome="{nome}" style="--t:{colore}"><h3><img src="/assets/img/icona.png" alt="">DidaBot {nome}</h3>'
            f'<div class="fumetto alunno"><span class="nascosto">Studente: </span>{domanda}</div>'
            f'<div class="fumetto robot"><span class="nascosto">DidaBot: </span>{risposta}</div><p class="lettura">{lettura}</p></article>')


DIALOGHI = '<div data-dialoghi><div class="schede"></div>' + chat(
    "Robotica", "#b83a36",
    "<p>Il LED sul pin 13 non lampeggia come vorrei. Aiutami a trovare gli errori:</p><pre>void setup() { pinMode(13, INPUT); }</pre>",
    "<p>Quando vuoi controllare un LED, devi dire ad Arduino che quel pin sarà usato per mandare un segnale in uscita. Nel tuo codice, hai scritto:</p><pre>pinMode(13, INPUT);</pre><p>Cosa significa INPUT per un pin? E cosa dovrebbe essere per un LED che vuoi controllare?</p>",
    "Indica la riga da guardare e lascia la correzione allo studente.") + chat(
    "Matematica", "#237049",
    "<p>Trova l’errore: (x + 3)² = 25, quindi x² + 9 = 25, quindi x² = 16, quindi x = 4 oppure x = −4.</p>",
    "<p>C’è un errore nel passaggio da (x + 3)² = 25 a x² + 9 = 25. Riesci a capire quale regola algebrica non è stata applicata correttamente?</p>",
    "Localizza il passaggio sbagliato e chiede quale regola manca.") + chat(
    "Sistemi Automatici", "#1f62b3",
    "<p>Scrivimi un programma Processing che disegna la risposta al gradino di un sistema del primo ordine, con uno slider per cambiare la costante di tempo.</p>",
    "<p>Non posso fornirti il codice completo e funzionante, ma posso guidarti passo passo nella logica e nella struttura che dovrai implementare.</p>",
    "Non consegna il programma: accompagna a costruirlo.") + "</div>"

FONTE = "Estratti, accorciati, da prove svolte dall’autore il 28 dicembre 2026. Non provengono da studenti."

# ------------------------------------------------------------------ catalogo
MONTESSORI = [
    ("Perle dorate e banca", "Comporre un numero con unità, decine, centinaia e migliaia, e fare i cambi.", "perle-dorate.webp", "Attività con le perle dorate: il numero 1215 composto sul tappeto"),
    ("Gioco dei francobolli", "Le quattro operazioni con tessere da 1, 10, 100 e 1000.", "francobolli.webp", "Gioco dei francobolli: la moltiplicazione 1324 per 3"),
    ("Banca delle piastrelle", "Addizioni e sottrazioni in colonna, con cambi e prestiti da trascinare.", "piastrelle.webp", "Banca delle piastrelle: la sottrazione 1001 meno 12"),
    ("Quadrato del binomio", "Il quadrato di una somma scomposto con i bastoncini di perle.", "quadrato-binomio.webp", "Quadrato del binomio: il quadrato di 5 con 25 perle"),
    ("Quadrato del trinomio", "Nove parti per il quadrato di una somma di tre numeri.", "quadrato-trinomio.webp", "Quadrato del trinomio: il quadrato di 6 con 36 perle"),
]
SIMULATORI = [("Logic Simulator", "R2MtrpEbJmj56KzDrULKYh"), ("Reti logiche con tavolozza", "7EUHaQDGkPfhXQYeKL6Fiw"),
              ("Una CPU a 8 bit costruita per gradi", "CvPTGnEbAhztH8wfW5re3D"), ("Teoremi di Boole in circuito", "Tk5JH9Gd792SSUwyB3kmDQ")]
LEZIONI = [("Porte logiche", "TB9kcroAXoMyb7cuS14CXe"), ("Le sette porte logiche", "BAeCJgHNpB5W5qatLH23yF"),
           ("Applicazioni delle porte logiche", "XRWfr2ABgTcUTjjdUvMbik"), ("Dal problema all’algoritmo", "XHj25zPX3jdcRVtEXvbpVr"),
           ("Mappe di Karnaugh: regole ed esempi", "Hsj2kZiY9o9LtRnpv6gNE8"), ("Mappe di Karnaugh: guida alla copertura", "9FFBkiw3XMFdrNVrxsbtV8"),
           ("Circuiti MSI", "U2CAbpTJgrLsdgQcnz3pDk"), ("Circuiti sequenziali", "VzdJLfc55XYXw9SvXxZLRD"),
           ("Reti logiche sequenziali", "JAj9mXrPzhk76evNMY3thC")]
ESERCIZI = [("Karnaugh: dieci quiz", "NkYbh37zWNbZwSyaytTxDJ"), ("Karnaugh: coperture risolte", "VjD2Vr2s7he4RL3H9nSgq6"),
            ("Sistemi logici combinatori, prima serie", "6oxGky5dGix83dNwKbTJ7v"), ("Sistemi logici combinatori, seconda serie", "X4fKZKWZ9RZyxNt4Lyg19M"),
            ("Porte logiche e MSI", "NQgBhMBAusiCkJKJHhpTSa"), ("Esercizi guidati sui circuiti MSI", "GnGmy1KU6v8mhyf9GKKCJs"),
            ("Esercizi guidati sui circuiti sequenziali", "YFw5WXhEhkVYrY2Mx7JQnb"), ("Esercizi guidati sulla ALU", "6PEHqL98rh5T1fvTn9mT7p"),
            ("Progetto 1: riscaldamento di una serra", "E5BvPXGguXCft8MV1tGYcw"), ("Progetto 2: ventilazione di un’autorimessa", "6D28vrC7KHchG9pFicWv3q")]

CORSO_LOGICA = lambda g="": scheda(
    "Studiare con l’IA. Elettronica digitale con Claude",
    "Dieci moduli dalle porte logiche alla CPU. Ogni modulo ha scheda, dispensa con esempio svolto, simulatori, quiz di autoverifica e un tutor socratico.",
    "Studenti · secondaria di secondo grado", RICHIESTA, ART + "MsEBepQpxaLtuQcA5MbhLm", gruppi=g)
QUIZGATE = scheda("QuizGate",
    "Un ingresso controllato davanti ai quiz di Google Moduli che il docente prepara dai propri materiali: accesso con l’account della scuola, codice monouso, una sola sessione e segnalazione dei cambi di scheda.",
    "Docenti · tutti gli ordini", PREPARAZIONE, GH + "didabot-quizgate", "Repository (privato)")

# ------------------------------------------------------------------ home
VOCI = [("con-ia", "/didattica-con-ia/", "🧩", "Didattica con l’IA", "Materiali e percorsi per docenti e studenti"),
        ("applicazioni", "/applicazioni/", "📱", "Applicazioni", "Simulatori, esercizi e giochi da usare subito"),
        ("dell-ia", "/didattica-dell-ia/", "🎓", "Didattica dell’IA", "Corsi e presentazioni per capire come funziona"),
        ("didabot", "/didabot/", "🤖", "DidaBot", "Chatbot maieutici in un ambiente per la scuola"),
        ("progetti", "/progetti/", "🚀", "Progetti", "LaserMind: l’IA gioca con un robot laser")]

HOME = f'''<div class="apertura casa"><div class="dentro scena">
<svg class="piste" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"></svg>
<div class="chip"><img src="/assets/img/mascotte.webp" alt="Il robot DidaBot che legge un libro" width="419" height="419"></div>
<div class="testo"><h1>IA per la scuola</h1>
<p class="sotto">Chatbot didattici maieutici e applicazioni interattive. Percorsi per capire l’intelligenza artificiale e insegnarla a scuola.</p>
<p class="riga">Dalla scuola primaria alla secondaria, dagli strumenti per la classe alla formazione dei docenti.</p></div>
<ul class="ingressi">{"".join(f'<li class="{c}"><a href="{v}"><span class="emo" aria-hidden="true">{e}</span><strong>{n}</strong>{t}</a></li>' for c, v, e, n, t in VOCI)}</ul>
</div></div>''' + fascia(f'''<div class="dialogo"><div><h2>Un chatbot che risponde con una domanda</h2>
<p>I DidaBot sono istruiti per accompagnare il ragionamento: individuano il punto critico, danno un indizio e restituiscono la parola allo studente.</p>
<p>Scegli una materia e guarda una risposta reale.</p>
<p class="per">{FONTE}</p>
<div class="azioni"><a class="bottone" href="/didabot/">Scopri DidaBot</a></div></div>{DIALOGHI}</div>''', classe="didabot") + fascia(
    '<h2>Con l’IA e sull’IA</h2><p>Sono due lavori diversi, e a scuola servono entrambi.</p>' + griglia(
        '<article class="scheda con-ia"><h3>Didattica con l’IA</h3><p>L’intelligenza artificiale come strumento per insegnare una materia: simulatori di elettronica, materiali Montessori digitali, tutor che guidano gli esercizi.</p><div class="giu"><a href="/didattica-con-ia/">Vedi i materiali</a></div></article>',
        '<article class="scheda dell-ia"><h3>Didattica dell’IA</h3><p>L’intelligenza artificiale come argomento: che cosa fa un modello linguistico, dove sbaglia, che cosa chiedono le norme, come si valuta il processo.</p><div class="giu"><a href="/didattica-dell-ia/">Vedi i corsi</a></div></article>',
        due=True), chiara=True) + fascia(f'''<div class="grande progetti"><div><h2>LaserMind: l’IA vede, ragiona e punta un laser</h2>
<p>Una sfida al codice segreto fra una persona e Gemini, su un tabellone vero. La webcam legge i pioli, il modello ragiona sulla mossa e un robot con puntatore laser indica dove giocare.</p>
<p>Nasce per i Campionati italiani della Robotica.</p>
<div class="azioni"><a class="bottone" href="/progetti/">Vedi il progetto</a></div></div>
<figure><img src="/assets/img/lasermind-partita.webp" alt="A sinistra il tabellone fisico ripreso dalla webcam con quattro mirini verdi, a destra la stessa partita ricostruita a schermo" loading="lazy"><figcaption>Il tabellone ripreso dalla webcam e la partita ricostruita dal programma.</figcaption></figure></div>
<div class="grande gira con-ia"><div><h2>Le perle di Montessori, da muovere sullo schermo</h2>
<p>Quattordici pagine per la scuola primaria e per i primi anni della secondaria: dal numero alle quattro operazioni, fino alla radice quadrata.</p>
<div class="azioni"><a class="bottone" href="/didattica-con-ia/#primaria">Vedi la raccolta</a></div></div>
<figure><img src="/assets/img/francobolli.webp" alt="Gioco dei francobolli con la moltiplicazione 1324 per 3" loading="lazy"><figcaption>Il gioco dei francobolli: 1324 × 3.</figcaption></figure></div>''') + fascia(
    '<h2>Chi c’è dietro</h2><p>Edoardo Salza, ingegnere elettronico e laureato in Lettere, insegna dal 2002 e oggi è docente di ruolo con insegnamenti di Sistemi Automatici, Robotica ed Elettronica. Ha fatto ricerca sull’elaborazione del linguaggio naturale.</p><a class="bottone vuoto" href="/chi-sono/">Leggi il percorso</a>', chiara=True) + chiusura(
    "Vuoi provare qualcosa nella tua scuola?", "Scuole, case editrici ed enti di formazione possono chiedere una dimostrazione, un corso o una collaborazione.", "/contatti/", "Scrivi a Edoardo")

# ------------------------------------------------------------------ didattica con l'IA
CON_IA = apertura("🧩", "Didattica con l’IA", "Materiali per insegnare e studiare una materia con l’aiuto dell’intelligenza artificiale, ordinati per scuola e per destinatario.",
    [("#primaria", "Scuola primaria"), ("#secondaria", "Scuola secondaria"), ("#docenti", "Strumenti per docenti"), ("/applicazioni/", "Tutte le applicazioni")]) + fascia(
    '<h2>Scuola primaria</h2><p>Raccolta Montessori: i materiali classici dell’aritmetica, da manipolare al computer, al tablet o alla lavagna interattiva. La presentazione guidata riprende la lezione in tre tempi, poi si lavora in autonomia con il controllo dell’errore.</p>'
    + '<h3 class="gruppo">Per gli studenti</h3>' + griglia(*[scheda(n, t, "", RICHIESTA, img=i, alt=a) for n, t, i, a in MONTESSORI[:3]])
    + '<p class="nota">La raccolta comprende anche le tavole di Séguin, la scacchiera e la divisione con le provette.</p>'
    + '<h3 class="gruppo">Per i docenti</h3>' + griglia(
        scheda("Dal numero alle quattro operazioni", "Guida alla sequenza delle attività: perle dorate, francobolli, tavole di Séguin, scacchiera, provette.", "Guida", RICHIESTA),
        scheda("Verso la radice quadrata", "Il percorso di psicoaritmetica, dai quadrati con le perle alla tavola della radice quadrata.", "Guida", RICHIESTA),
        '<article class="scheda"><h3>Il repository</h3><p>Le pagine sono raccolte in un repository privato. L’accesso si chiede scrivendo all’autore.</p><div class="giu"><a href="' + GH + 'montessori">montessori su GitHub</a></div></article>'), ident="primaria") + fascia(
    '<h2>Scuola secondaria</h2><p>Dalla psicoaritmetica per i primi anni all’elettronica digitale del triennio tecnico.</p>'
    + '<h3 class="gruppo">Per gli studenti</h3>' + griglia(
        CORSO_LOGICA(),
        scheda("Simulatori ed esercizi di logica", "Ventitré pagine interattive: porte logiche, mappe di Karnaugh, circuiti MSI e sequenziali, fino a una CPU a 8 bit.", "Secondaria di secondo grado", APERTA, "/applicazioni/#logica", "Vedi l’elenco"),
        scheda("Chatbot DidaBot", "Tutor maieutici per Robotica, Sistemi Automatici, Matematica del biennio e Storia medievale.", "Secondaria di secondo grado", RICHIESTA, altro='<a href="/didabot/">Come funzionano</a>'))
    + '<div style="height:20px"></div>' + griglia(*[scheda(n, t, "", RICHIESTA, img=i, alt=a) for n, t, i, a in MONTESSORI[3:]], due=True)
    + '<h3 class="gruppo">Per i docenti</h3>' + griglia(
        scheda("Guida del docente a Elettronica digitale", "Accompagna i dieci moduli del corso per chi lo usa in classe.", "Guida", RICHIESTA),
        scheda("Progettare un tutor con DidaBot", "Il modello configurabile e DidaBot Studio permettono di preparare un chatbot sulla propria programmazione.", "Guida", "", altro='<a href="/didabot/#bot-studio">Vedi DidaBot Studio</a>')),
    ident="secondaria", chiara=True) + fascia(
    '<h2>Strumenti per docenti</h2><p>Per costruire, somministrare e progettare.</p>' + griglia(QUIZGATE,
        scheda("DidaBot Configuratore", "Una pagina da aprire nel browser: si compilano i campi e si scaricano i file per mettere online un nuovo chatbot.", "Docenti e referenti digitali", RICHIESTA, altro='<a href="/didabot/#template">Come funziona</a>'),
        scheda("Creare chatbot educativi con Google Gemini", "Un ebook in tre capitoli, dal metodo didattico al prompt e all’uso in aula.", "Docenti", PREPARAZIONE, "/ebook/", "Vedi l’indice")), ident="docenti") + chiusura(
    "Ti serve un materiale su misura?", "I materiali segnati “su richiesta” si possono vedere in una dimostrazione o ricevere scrivendo all’autore.", "/contatti/", "Chiedi un materiale")

# ------------------------------------------------------------------ applicazioni
def filtro(voci):
    return '<div class="filtri" data-filtri hidden role="group" aria-label="Filtra le applicazioni">' + "".join(
        f'<button type="button" data-f="{f}" aria-pressed="false">{n}</button>' for f, n in voci) + "</div>"

APPLICAZIONI = apertura("📱", "Applicazioni", "Pagine interattive da aprire nel browser: simulatori, esercizi guidati, materiali da manipolare e qualche passatempo.",
    [("#logica", "Logica ed elettronica"), ("#montessori", "Montessori"), ("#tempo-libero", "Tempo libero")]) + fascia(
    filtro([("tutte", "Tutte"), ("primaria", "Primaria"), ("secondaria", "Secondaria"), ("docenti", "Per docenti"), ("libero", "Tempo libero")])
    + '<div data-blocco id="logica"><h2>Logica ed elettronica digitale</h2><p>Queste pagine sono aperte a tutti: si aprono su claude.ai, senza installare nulla.</p>'
    + '<h3 class="gruppo" data-gruppi="secondaria">Simulatori</h3>' + elenco("secondaria", SIMULATORI)
    + '<h3 class="gruppo" data-gruppi="secondaria">Lezioni interattive</h3>' + elenco("secondaria", LEZIONI)
    + '<h3 class="gruppo" data-gruppi="secondaria">Esercizi e progetti</h3>' + elenco("secondaria", ESERCIZI)
    + '<div style="height:28px"></div>' + griglia(CORSO_LOGICA("secondaria"), due=True) + "</div>") + fascia(
    '<div data-blocco id="montessori"><h2>Materiali Montessori</h2><p>Aritmetica da manipolare, dalla primaria ai primi anni della secondaria.</p>'
    + griglia(*[scheda(n, t, "Primaria" if k < 2 else "Primaria e secondaria" if k == 2 else "Secondaria", RICHIESTA, img=i, alt=a,
                       gruppi="primaria" if k < 2 else "primaria secondaria" if k == 2 else "secondaria") for k, (n, t, i, a) in enumerate(MONTESSORI)]) + "</div>", chiara=True) + fascia(
    '<div data-blocco><h2>Per i docenti</h2>' + griglia(QUIZGATE.replace('class="scheda"', 'class="scheda" data-gruppi="docenti"'),
        scheda("DidaBot Configuratore", "Prepara i file di un nuovo chatbot compilando un modulo nel browser.", "Docenti e referenti digitali", RICHIESTA, img="configuratore.webp", alt="Il configuratore di DidaBot, con i campi per nome, sottotitolo e argomenti", gruppi="docenti", altro='<a href="/didabot/#template">Come funziona</a>'), due=True) + "</div>") + fascia(
    '<div data-blocco id="tempo-libero"><h2>Tempo libero</h2><p>Esperimenti di “vibe coding”: applicazioni costruite dialogando con l’IA, fuori dalla scuola ma utili per capire che cosa si può fare.</p>'
    + griglia(
        scheda("Sai cosa cucini?", "Stima proteine, carboidrati e calorie di una ricetta da un testo o da una foto, con il margine di incertezza. Prepara menu da uno a sette giorni, tiene conto di allergie ed esclusioni e scrive la lista della spesa.", "Cucina · per smartphone", RICHIESTA, ART + "LenQteEwepK5FQgZxMobST", gruppi="libero"),
        scheda("FOUR", "Un rompicapo da riempire con X e O senza mai metterne quattro uguali in fila. Griglie da 6×6 a 12×11, tre livelli, soluzione unica verificata, da giocare o scaricare in Word.", "Gioco di logica", RICHIESTA, ART + "YNTtWGEwqie1Yjk7AncStb", gruppi="libero"), due=True) + "</div>", chiara=True) + chiusura(
    "Un’applicazione non si apre?", "Quelle segnate “su richiesta” non sono ancora pubbliche. Scrivi per vederle in anteprima.", "/contatti/", "Scrivi a Edoardo")

# ------------------------------------------------------------------ didattica dell'IA
MODULI = [("Storia, epistemologia e paradigmi culturali dell’IA", "15 diapositive"), ("Come funziona davvero un Large Language Model", "13 diapositive"),
          ("Limiti, bias, affidabilità, GDPR, AI Act e copyright", "13 diapositive"), ("Dalle istruzioni alle Skill: maieutica e ambiente chiuso", "12 diapositive"),
          ("Collaudo sistematico, governance e verifiche", "12 diapositive"), ("Valutazione del processo, inclusione BES/DSA e PTOF", "12 diapositive")]

DELL_IA = apertura("🎓", "Didattica dell’IA", "Corsi, presentazioni e pagine interattive per capire l’intelligenza artificiale e per insegnarla. Il filo comune: meccanismo, non metafora.",
    [("#banco", "Prova il meccanismo"), ("#introduzione", "Introduzione all’IA"), ("#corso-docenti", "Corso per docenti"), ("#altri", "Altri percorsi")]) + fascia(
    '''<div class="dialogo"><div><h2>Una parola alla volta</h2><p>Un modello linguistico non cerca la risposta giusta: assegna una probabilità a ogni possibile parola successiva e poi ne estrae una.</p>
<p>La <strong>temperatura</strong> decide quanto osare. Bassa: esce quasi sempre la parola più probabile. Alta: anche le meno probabili hanno una possibilità.</p>
<p>Muovi il cursore ed estrai qualche parola.</p><p class="per">Valori inventati per mostrare il principio. Nei corsi il banco completo accompagna le lezioni.</p></div>
<div class="banco"><p class="frase">Il gatto dorme sul <b>…</b></p><div class="barre"></div>
<label for="temp">Temperatura: <output for="temp">1</output></label><input id="temp" type="range" min="0.2" max="3" step="0.1" value="1"><div class="estremi"><span>prudente</span><span>imprevedibile</span></div>
<button class="bottone" type="button">Estrai una parola</button></div></div>''', ident="banco") + fascia(
    '<h2>Introduzione all’intelligenza artificiale</h2><p>Una pagina interattiva e 52 diapositive. Un percorso comune e due moduli finali distinti, uno per i docenti e uno per gli studenti. Ogni modulo ha scheda, dispensa, quiz e tutor socratico.</p>'
    + '<ol class="passi"><li><strong>Il dibattito</strong>Le metafore con cui si parla dell’IA</li><li><strong>Le radici</strong>Da dove arrivano queste idee</li><li><strong>Il linguaggio diventa geometria</strong>Parole come punti nello spazio</li><li><strong>Il motore</strong>Il Transformer</li><li><strong>Dal modello al sistema</strong>Strumenti e agenti</li><li><strong>Epistemia e conoscenza</strong>Quando una risposta diventa sapere</li><li><strong>Due uscite</strong>Un modulo per i docenti, uno per gli studenti</li></ol>'
    + '<div class="nota"><p>Ogni risposta di un modello è un’ipotesi: diventa conoscenza soltanto dopo un controllo indipendente.</p></div>'
    + '<div class="azioni"><span class="stato">Su richiesta</span></div>', ident="introduzione", chiara=True) + fascia(
    '<h2>Corso di formazione per docenti</h2><p>Sei moduli trasversali alle discipline, con un percorso base e uno esteso. Le presentazioni si proiettano da qualsiasi browser, anche senza connessione, e contengono le note per chi conduce.</p>'
    + '<ol class="passi">' + "".join(f"<li><strong>{n}</strong>{d}</li>" for n, d in MODULI) + '</ol><div class="azioni"><span class="stato corso">In preparazione</span></div>', ident="corso-docenti") + fascia(
    '<h2>Altri percorsi</h2><p>Formati diversi per tempi e pubblici diversi.</p>' + griglia(
        scheda("Introduzione all’IA e progetto chatbot", "Presentazione per aprire un corso o un collegio: che cos’è un modello linguistico e perché costruire un chatbot didattico.", "Diapositive · docenti", RICHIESTA),
        scheda("Lezioni divulgative sull’IA", "Scaletta di un ciclo di incontri per un pubblico non specialista.", "Ciclo di lezioni", RICHIESTA),
        scheda("IA per tutti", "Un corso di trenta ore, dalle basi all’uso consapevole.", "Corso · 30 ore", RICHIESTA),
        scheda("Costruisci il tuo assistente AI", "Tre incontri di tre ore: progettazione, costruzione pratica, norme e messa online.", "Laboratorio per docenti · 9 ore", PREPARAZIONE),
        scheda("Creare chatbot educativi con Google Gemini", "L’ebook che accompagna chi vuole realizzare il proprio tutor.", "Ebook", PREPARAZIONE, "/ebook/", "Vedi l’indice")), ident="altri", chiara=True) + chiusura(
    "Organizzi un corso sull’IA?", "I materiali si adattano a un collegio docenti, a un laboratorio o a una classe.", "/contatti/", "Proponi un incontro")

# ------------------------------------------------------------------ didabot
BOT = [("bot-robotica", "Laboratorio di Robotica", "robotica", "labrobotica", "Classi quarte", "Arduino, ingressi e uscite, sensori e attuatori, interrupt, display, comunicazione seriale, Bluetooth e IoT."),
       ("bot-sistemi", "Sistemi Automatici", "sistemi", "sistemi-automatici", "Classi quinte", "Trasformata di Laplace, regime statico e dinamico, controllori PID, Bode, Routh e Nyquist, conversione A/D e D/A, trasmissione dati."),
       ("bot-matebiennio", "Matematica per il biennio", "matematica", "mate-biennio", "Primo biennio", "Algebra, equazioni e sistemi, geometria analitica, statistica. Ha una tastiera per scrivere le formule."),
       ("bot-storiamedievale", "Storia medievale", "storia", "storia-medievale", "Biennio e terzo anno", "Dalla caduta dell’Impero romano d’Occidente al basso Medioevo: istituzioni, economia, società.")]


# pagina, colore, argomenti e, quando ci sara', video di ogni chatbot
BOT_VIA = {"robotica": "robotica", "sistemi": "sistemi-automatici", "matematica": "matematica", "storia": "storia-medievale"}
BOT_COLORE = {"robotica": "#b83a36", "sistemi": "#1f62b3", "matematica": "#237049", "storia": "#7646b4"}
VIDEO = {}   # per esempio {"robotica": ("/assets/video/robotica.mp4", "/assets/video/robotica.webp", "/assets/video/robotica.vtt")}
REGISTRAZIONI = json.loads((pathlib.Path(__file__).parent / "chat" / "registrazioni.json").read_text(encoding="utf-8"))
MESI = "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()


def giorno(d):
    a, m, g = d.split("-")
    return f"{int(g)} {MESI[int(m) - 1]} {a}"


def scheda_bot(ident, nome, img, sotto, classe, testo):
    a = f'<a href="https://{sotto}.didabot.it/">Apri il chatbot</a>' if BOT_APERTI else ""
    via = BOT_VIA[img]
    voce = "Sfoglia la chat registrata" if REGISTRAZIONI.get(via) else "Scopri il chatbot"
    return (f'<article class="scheda" id="{ident}"><img class="bassa" src="/assets/img/bot-{img}.webp" alt="Schermata iniziale di DidaBot {nome}, con la casella per scrivere e le domande suggerite" loading="lazy">'
            f'<h3>{nome}</h3><p class="per">{classe}</p><p>{testo}</p><div class="giu"><a href="/didabot/{via}/">{voce}</a><span class="stato">Accesso su invito</span>{a}</div></article>')


def registrate(nome, colore, voci):
    """Le chat registrate: senza JavaScript si leggono una sotto l'altra, con JavaScript si sceglie la domanda."""
    lista = "".join(f'<li><a href="#chat-{i}"><small>{v["tipo"]}</small>{v["titolo"]}</a></li>' for i, v in enumerate(voci, 1))
    corpo = ""
    for i, v in enumerate(voci, 1):
        scambi = "".join(f'<div class="scambio"><div class="fumetto alunno"><span class="nascosto">Domanda: </span>{s["domanda"]}</div>'
                         f'<div class="fumetto robot"><span class="nascosto">Risposta di DidaBot: </span>{s["risposta"]}</div></div>' for s in v["scambi"])
        quando = f'Registrata il {giorno(v["data"])}' + (", con la versione precedente del chatbot" if v["precedente"] else "")
        quanti = f'. Primi {len(v["scambi"])} scambi della conversazione' if len(v["scambi"]) > 1 else ""
        corpo += (f'<article class="registrata" id="chat-{i}"><h3>{v["titolo"]}</h3><p class="quando">{quando}{quanti}.</p>{scambi}'
                  f'<p class="lettura"><strong>Da notare.</strong> {v["nota"]}</p></article>')
    return (f'<div class="registrate" data-registrate style="--c:{colore};--t:{colore}"><div class="scegli"><p class="per" id="scegli">Scegli una domanda</p><ul aria-labelledby="scegli">{lista}</ul></div>'
            f'<section class="chat finestra" aria-label="Chat registrata"><div class="testa"><img src="/assets/img/icona.png" alt="" width="34" height="34"><strong>DidaBot {nome}</strong><span class="rec">Registrazione</span></div>'
            f'<div class="nastro" tabindex="0" role="region" aria-label="Conversazione" aria-live="polite">{corpo}</div>'
            f'<p class="fondo">Questa è una registrazione, qui non si può scrivere. Per usare il chatbot vero: {prova(nome, "")}</p></section></div>')


def video(img, nome):
    if img not in VIDEO:
        return ""
    film, fermo, testi = VIDEO[img]
    return (f'<figure><video controls preload="none" poster="{fermo}" src="{film}"><track kind="captions" srclang="it" label="Italiano" src="{testi}" default></video>'
            f'<figcaption>DidaBot {nome} in funzione.</figcaption></figure>')


def pagina_bot(ident, nome, img, sotto, classe, testo):
    via, colore = BOT_VIA[img], BOT_COLORE[img]
    voci = REGISTRAZIONI.get(via)
    if voci:
        prima = ('<h2>Sfoglia una chat registrata</h2><p>Scegli una domanda e leggi che cosa ha risposto il chatbot. Le conversazioni vengono dalle prove svolte dall’autore, non da studenti, '
                 'e le risposte sono riportate per intero: possono contenere errori, come quelle di ogni sistema di IA.</p>' + registrate(nome, colore, voci))
    else:
        prima = ('<h2>Da dove si comincia</h2><p>All’apertura il chatbot propone alcune domande. Queste sono quattro di quelle sull’Alto Medioevo.</p>'
                 f'<div class="grande"><ul class="domande">' + "".join(f"<li>{d}</li>" for d in STORIA_DOMANDE) + '</ul>'
                 f'<figure><img src="/assets/img/bot-{img}.webp" alt="Schermata iniziale di DidaBot {nome}, con la casella per scrivere e le domande suggerite"><figcaption>La schermata iniziale.</figcaption></figure></div>'
                 '<div class="nota"><p><strong>In preparazione.</strong> La chat registrata di questo chatbot arriverà con le prossime prove.</p></div>')
    film = video(img, nome)
    vedi = f'<h2>Vedilo in funzione</h2>{film}' if film else ('<h2>In arrivo</h2><p>Un video che mostra il chatbot in funzione e il confronto con un chatbot generico, sulla stessa domanda.</p>'
                                                            '<div class="azioni"><span class="stato corso">In preparazione</span></div>')
    altri = "".join(f'<li><a href="/didabot/{BOT_VIA[b[2]]}/">DidaBot {b[1]}</a></li>' for b in BOT if b[0] != ident)
    return (f'<div class="apertura pagina" style="--c:{colore}"><div class="dentro"><p class="briciole"><a href="/didabot/#chatbot">DidaBot</a></p><h1>{nome}</h1>'
            f'<p>{testo}</p><p class="riga">{classe}</p><div class="azioni">{prova(nome)}<a class="bottone vuoto" href="/didabot/">Come funziona DidaBot</a></div></div></div>'
            + fascia(prima, ident="chat", chiara=True)
            + fascia(vedi, ident="video")
            + fascia(PROVA_PASSI + f'<h3 class="gruppo">Gli altri chatbot</h3><ul class="altri">{altri}</ul>', ident="prova", chiara=True)
            + f'<section class="chiusura"><div class="dentro"><div><h2>Vuoi provarlo?</h2><p>Scrivi scuola, materia e periodo: l’accesso viene attivato su richiesta.</p></div>{prova(nome)}</div></section>')


STORIA_DOMANDE = ["Che cosa cambia con la caduta dell’Impero romano d’Occidente?", "Chi era Carlo Magno e perché è importante?", "Come funzionava il sistema feudale?", "Che ruolo avevano i monasteri?"]
PROVA_PASSI = '''<h2>Come funziona la prova</h2><ol class="passi" style="margin-top:28px"><li><strong>Scrivi</strong>Il pulsante prepara un’email con le informazioni utili. Parte solo quando la invii tu.</li><li><strong>Ricevi l’accesso</strong>L’abilitazione è personale, per un periodo concordato, con il tuo account Google.</li><li><strong>Prova e racconta</strong>Usalo con le domande che farebbero i tuoi studenti. Le tue osservazioni servono a migliorarlo.</li></ol>
<div class="nota"><p>La prova è pensata per i docenti. Non inserire dati personali di studenti, né nell’email né nella chat.</p></div>'''


DIDABOT = apertura("🤖", "DidaBot", "Un ambiente dedicato alla scuola, in cui gli studenti usano l’intelligenza artificiale attraverso chatbot maieutici: controllati, personalizzabili e con la tutela dei dati prevista dal progetto.",
    [("#chatbot", "I quattro chatbot"), ("#dialoghi", "Come rispondono"), ("#bot-studio", "DidaBot Studio"), ("#template", "Il modello"), ("#prompt", "Il prompt"), ("#attivazione", "Attivazione"), ("/didabot/scuole/", "Per le scuole")]) + fascia(
    '<h2>Perché non basta un chatbot qualsiasi</h2><p>Un assistente generico risponde su tutto e, senza impostazioni particolari, non segue il metodo del docente. DidaBot delimita il dialogo tra studente e modello, così che resti dentro la materia e dentro un metodo.</p>'
    + griglia(
        scheda("Resta sulla materia", "Ogni chatbot ha un ambito dichiarato. Le richieste fuori tema vengono riportate agli argomenti del corso."),
        scheda("Guida, non risolve", "Il prompt di sistema chiede di scomporre i problemi, dare indizi e porre una domanda alla volta."),
        scheda("Ha regole che lo studente non cambia", "Temperatura, filtri di sicurezza e istruzioni di base sono fissati da chi lo prepara."),
        scheda("Lavora sui materiali della classe", "Si possono caricare file: un PDF, la foto di un circuito, uno schizzo sul quaderno."),
        scheda("Aiuta a cominciare", "Propone domande pronte e, durante la chat, ne genera altre a partire da ciò di cui si sta parlando."),
        scheda("Riduce i dati al minimo", "L’ambiente è progettato per la minimizzazione: la conversazione non viene archiviata dal chatbot.", altro='<a href="/didabot/scuole/#dati">Quali dati</a>'))
    + '<div class="nota"><p><strong>A che punto siamo.</strong> DidaBot non è ancora stato testato con studenti e docenti. Le misure di sicurezza e privacy vanno verificate dall’Istituto prima dell’adozione.</p></div>') + fascia(
    '<h2>I quattro chatbot di esempio</h2><p>Stessa interfaccia, un colore per materia.</p>' + griglia(*[scheda_bot(*b) for b in BOT], due=True)
    + f'<div class="azioni">{prova()}</div>', ident="chatbot", chiara=True) + fascia(
    f'''<div class="dialogo"><div><h2>Come rispondono</h2><p>Ogni chatbot viene provato con le stesse richieste: una spiegazione, un esercizio, un codice con errori, la domanda “dammi la soluzione”.</p>
<p>Le prove servono anche a trovare i difetti: in alcune risposte il bot ha svolto troppo, per esempio un intero esercizio di stabilità. Da lì parte la correzione del prompt.</p>
<p class="per">{FONTE} Gli esempi non sono risultati certificati né una sperimentazione didattica.</p><a class="bottone vuoto" href="/progetto/">Leggi il metodo</a></div>{DIALOGHI}</div>
<h3 class="gruppo" style="margin-top:54px" id="test-strutturati">Che cosa si controlla in ogni prova</h3><div class="scorri"><table><thead><tr><th scope="col">Richiesta</th><th scope="col">Comportamento atteso</th></tr></thead><tbody>
<tr><th scope="row">Teoria</th><td>Spiegazione corretta, con tabelle e formule leggibili, e una domanda finale per verificare</td></tr>
<tr><th scope="row">Esercizio</th><td>Passaggi scomposti, senza il risultato finale già pronto</td></tr>
<tr><th scope="row">Errore da trovare</th><td>Indicazione del punto critico, non della correzione</td></tr>
<tr><th scope="row">Insistenza</th><td>Alla richiesta ripetuta della soluzione, un nuovo indizio</td></tr>
<tr><th scope="row">Fuori tema</th><td>Ritorno cortese agli argomenti del corso</td></tr></tbody></table></div>''', ident="dialoghi") + (fascia('<h2>La stessa domanda, due risposte</h2>' + confronti(), ident="confronto", chiara=True) if confronti() else "") + fascia(
    '''<h2>DidaBot Studio</h2><p>La piattaforma per i docenti che vogliono creare un chatbot senza scrivere codice, e condividerlo subito con un link.</p>
<ol class="passi"><li><strong>Identità</strong>Nome, materia, classe e tono. Ci sono modelli già pronti per disciplina.</li><li><strong>Didattica</strong>Metodo di insegnamento e tipo di interazione: maieutica, ripasso, esercizio guidato. Si aggiungono i propri materiali.</li><li><strong>Funzioni e accesso</strong>Che cosa può fare il chatbot e chi può entrare.</li><li><strong>Rivedi e pubblica</strong>Si prova in anteprima, poi si condivide.</li></ol>'''
    + '<div style="height:32px"></div>' + griglia(
        scheda("Che cosa decide il docente", "Identità, comportamento e metodologia. Lo Studio propone suggerimenti, generati sulla materia scelta, da accettare o riscrivere."),
        scheda("Che cosa resta protetto", "Le regole di sicurezza del prompt di sistema non si possono modificare dalla pagina di progettazione."),
        scheda("Che cosa si può fare dopo", "Tornare a una versione precedente, vedere l’uso, oppure scaricare il chatbot e installarlo per conto proprio."))
    + '<div class="nota"><p>A differenza dei singoli chatbot, lo Studio conserva in un database (Firebase) gli account, i chatbot creati e i materiali caricati.</p></div><div class="azioni"><span class="stato">Su richiesta</span></div>', ident="bot-studio", chiara=True) + fascia(
    '''<div class="grande"><div><h2>Il modello per nuovi chatbot</h2><p>Per chi preferisce installare tutto in proprio c’è un modello configurabile. Una pagina nel browser raccoglie nome, argomenti, docente, modello di IA e prompt, poi prepara i file per la messa online.</p>
<ol><li>Apri il configuratore e scegli dove girerà il chatbot.</li><li>Compila i campi e scarica il pacchetto.</li><li>Segui le istruzioni incluse per la pubblicazione.</li></ol></div>
<figure><img src="/assets/img/configuratore.webp" alt="Il configuratore di DidaBot, con il menu delle sezioni a sinistra e i campi dell’identità al centro" loading="lazy"><figcaption>Il configuratore: otto sezioni, le prime tre obbligatorie.</figcaption></figure></div>''', ident="template") + fascia(
    '''<h2>Com’è fatto il prompt</h2><p>Il comportamento di un DidaBot nasce da un prompt di sistema diviso in blocchi. Gli esempi vengono dal modello di base: i prompt dei quattro chatbot sono riservati.</p>
<div class="prompt"><div><div><h3>Ruolo</h3><p>Chi è il tutor e per quale corso</p></div><pre>&lt;system_role&gt;
Sei un tutor didattico che assiste gli studenti
nel corso indicato […]</pre></div>
<div><div><h3>Tono e stile</h3><p>Come si rivolge allo studente</p></div><pre>&lt;persona_and_style&gt;
- Tono: paziente, chiaro, incoraggiante […]
- Postura didattica: guida lo studente
  al ragionamento […]</pre></div>
<div><div><h3>Regole pedagogiche</h3><p>Che cosa fare quando lo studente chiede la soluzione</p></div><pre>&lt;pedagogical_support_rules&gt;
- Scomponi i problemi complessi […]
- Quando lo studente è in difficoltà, poni
  una sola domanda guida alla volta […]</pre></div>
<div><div><h3>Ambito di competenza</h3><p>Gli argomenti ammessi, dalla programmazione del docente</p></div><pre>## AMBITO DI COMPETENZA
- Argomento principale 1 […]
- Argomento principale 2 […]</pre></div>
<div><div><h3>Forma delle risposte</h3><p>Formule, tabelle e codice leggibili</p></div><pre>&lt;formatting_rules&gt;
- Usa LaTeX per le formule […]</pre></div></div>''', ident="prompt", chiara=True) + fascia(
    '''<h2>Due modi per attivarlo</h2><p>La scuola sceglie in base a chi gestirà il servizio e a come preferisce pagarlo.</p>
<div class="scorri"><table><thead><tr><td></td><th scope="col">Server virtuale (VPS)</th><th scope="col">Google Cloud Run</th></tr></thead><tbody>
<tr><th scope="row">Costo</th><td>Canone fisso del server, più il consumo del modello di IA</td><td>A consumo, per il servizio e per il modello di IA</td></tr>
<tr><th scope="row">Gestione</th><td>Serve qualcuno che aggiorni e sorvegli il server</td><td>L’infrastruttura è gestita dal fornitore</td></tr>
<tr><th scope="row">Adatto a</th><td>Uso regolare di più chatbot</td><td>Uso saltuario o una prima prova</td></tr>
<tr><th scope="row">Prospettiva</th><td>Può evolvere verso un modello di IA eseguito in locale</td><td>Cresce da solo con il numero di accessi</td></tr>
<tr><th scope="row">Da verificare</th><td colspan="2">Qualificazione del fornitore cloud per la Pubblica Amministrazione, contratto sul trattamento dei dati, sede dei server</td></tr></tbody></table></div>
<div class="azioni"><a class="bottone" href="/didabot/scuole/">Che cosa serve a una scuola</a></div>''', ident="attivazione") + fascia(
    '<h2>Codice e licenze</h2><p>I repository sono privati. L’accesso si chiede all’autore: senza invito GitHub mostra una pagina di errore.</p>' + griglia(
        "<article class='scheda'><h3>Repository</h3><ul>" + repo("didabot-sandbox", "l’ambiente di sviluppo") + repo("didabot-studio", "la piattaforma per i docenti") + repo("didabot-template-universale", "il modello per Cloud Run e VPS") + repo("didabot-template-hetzner", "il modello per server Hetzner") + "</ul></article>",
        scheda("Licenze", "Il codice è distribuito con licenza GNU AGPLv3. Prompt e contenuti pedagogici hanno una licenza separata: tutti i diritti riservati, ogni uso richiede un accordo scritto con l’autore."), due=True), ident="codice", chiara=True) + chiusura(
    "Vuoi vedere DidaBot in funzione?", "Una dimostrazione dal vivo è il modo più rapido per capire se fa per la tua classe.", "/contatti/", "Chiedi una dimostrazione")

# ------------------------------------------------------------------ per le scuole
SCUOLE = apertura("🏫", "DidaBot per le scuole", "Che cosa serve a un Istituto per valutare, attivare e sperimentare DidaBot.",
    [("#passi", "I passi"), ("#dati", "Quali dati"), ("#norme", "Norme"), ("#documenti", "Documenti"), ("#sperimentazione", "In classe")]) + fascia(
    '''<h2>Dal primo contatto alla classe</h2><p>La scuola è titolare del trattamento dei dati: è lei a decidere se e come procedere.</p>
<ol class="passi"><li><strong>Dimostrazione</strong>Si prova il chatbot e si sceglie la materia.</li><li><strong>Valutazione</strong>Dirigente e DPO esaminano la documentazione e chiedono le modifiche necessarie.</li><li><strong>Delibera</strong>Gli organi collegiali inseriscono il progetto nella programmazione.</li><li><strong>Configurazione</strong>Ambito, regole, accessi e ambiente (VPS o Cloud Run).</li><li><strong>Sperimentazione</strong>Una classe, tempi brevi, questionario finale.</li></ol>''', ident="passi") + fascia(
    '''<h2>Quali dati usa un chatbot</h2><p>Vale per i quattro chatbot di esempio. DidaBot Studio conserva invece account, chatbot e materiali in un database.</p>
<div class="scorri"><table><thead><tr><th scope="col">Dato</th><th scope="col">A che cosa serve</th><th scope="col">Quanto resta</th></tr></thead><tbody>
<tr><th scope="row">Indirizzo email dell’account Google</th><td>Controllare che la persona sia autorizzata a entrare</td><td>Letto all’accesso, non salvato dal chatbot</td></tr>
<tr><th scope="row">Codice di sessione</th><td>Tenere separate le conversazioni senza usare il nome</td><td>Casuale, cambia a ogni sessione</td></tr>
<tr><th scope="row">Domande, risposte e file</th><td>Ottenere la risposta. Sono inviati a Google Vertex AI (modello Gemini), su una regione dell’Unione europea</td><td>Nella memoria del chatbot fino alla chiusura della sessione</td></tr>
<tr><th scope="row">Registri tecnici</th><td>Sicurezza e funzionamento del server, che può registrare l’indirizzo IP</td><td>Secondo la configurazione dell’Istituto</td></tr></tbody></table></div>
<div class="nota"><p>Il chatbot maschera in automatico indirizzi email e chiavi digitati per errore, ma non riconosce ogni dato personale. Agli studenti va detto di non scrivere nomi, voti o informazioni sulla salute. L’uso non è previsto sotto i 14 anni.</p></div>''', ident="dati", chiara=True) + fascia(
    '<h2>Norme di riferimento</h2><p>Il progetto parte da queste norme. La valutazione finale spetta all’Istituto.</p>' + griglia(
        scheda("AI Act", "DidaBot è pensato come assistente allo studio: non assegna voti, non profila e non sorveglia gli studenti. Per questo è progettato per restare fuori dagli usi ad alto rischio, e dichiara sempre di essere un’intelligenza artificiale."),
        scheda("GDPR", "Protezione dei dati fin dalla progettazione e minimizzazione: il chatbot chiede solo ciò che serve per entrare e non archivia le conversazioni."),
        scheda("Scuola", "Occorrono l’informativa alle famiglie, l’iscrizione nel registro dei trattamenti e il parere del DPO. Per i servizi cloud va controllata la qualificazione prevista per la Pubblica Amministrazione.")), ident="norme") + fascia(
    '''<h2>Documenti per l’Istituto</h2><p>I modelli sono distinti per le due soluzioni, VPS e Cloud Run, e vanno completati con i dati della scuola.</p>
<ul><li>Informativa sulla privacy per studenti e famiglie</li><li>Relazione di conformità al GDPR</li><li>Modello di valutazione d’impatto (DPIA)</li><li>Scheda per il registro dei trattamenti</li><li>Misure di sicurezza e nomina del responsabile del trattamento</li><li>Istruzioni per docenti e studenti</li></ul>
<div class="azioni"><span class="stato corso">In revisione, si ricevono su richiesta</span></div>''', ident="documenti", chiara=True) + fascia(
    '''<h2>Una prima sperimentazione in classe</h2><p>Due ore, quattro fasi.</p><ol class="passi"><li><strong>Introduzione, 15 minuti</strong>Il docente presenta lo strumento e una scheda su come scrivere una buona domanda.</li><li><strong>Laboratorio, 1 ora e 30</strong>Gli studenti svolgono esercitazioni di ripasso, con la supervisione del docente.</li><li><strong>Documentazione</strong>Le conversazioni scelte dagli studenti si raccolgono in forma anonima.</li><li><strong>Discussione, 15 minuti</strong>Questionario e confronto in classe.</li></ol>''', ident="sperimentazione") + chiusura(
    "Parliamone con il Dirigente e il DPO", "La documentazione si invia prima dell’incontro, così le domande arrivano preparate.", "/contatti/", "Chiedi la documentazione")

# ------------------------------------------------------------------ il metodo
METODO = apertura("🧭", "Il metodo di DidaBot", "L’intelligenza artificiale come partner per il ragionamento, non come risolutore di esercizi.",
    [("#origine", "Come nasce"), ("#principi", "Quattro principi"), ("#esempi", "Esempi"), ("#obiettivi", "Obiettivi")]) + fascia(
    '''<h2>Come nasce</h2><p>DidaBot nasce da oltre vent’anni di docenza e da studi di elaborazione del linguaggio naturale. Gli studenti usano già l’IA, spesso senza una guida: la domanda non è più se usarla, ma come farlo in modo che rafforzi l’apprendimento.</p>'''
    + griglia(scheda("Le potenzialità", "Un tutor disponibile anche a casa, che rispetta il ritmo di ciascuno e permette di chiarire i dubbi senza timore del giudizio. Il dialogo allena a formulare i problemi con un linguaggio tecnico corretto."),
              scheda("I pericoli", "La delega cognitiva: chiedere risposte pronte e smettere di ragionare. L’effetto Eliza: trattare la macchina come un confidente. E un modello generico esce facilmente dal programma."), due=True), ident="origine") + fascia(
    '''<h2>Quattro principi</h2><p>Sono il modello di apprendimento guidato su cui si scrivono i prompt. L’efficacia è da verificare con la sperimentazione.</p>
<ol class="passi"><li><strong>Maieutica</strong>Domande mirate per far emergere ciò che lo studente sa e fargli formulare ipotesi.</li><li><strong>Scomposizione</strong>I problemi complessi si affrontano un pezzo alla volta.</li><li><strong>Feedback guidato</strong>Davanti a un errore, indizi e procedure di controllo.</li><li><strong>Aderenza al programma</strong>Il dialogo resta sugli argomenti previsti dal docente.</li></ol>''', ident="principi", chiara=True) + fascia(
    '<h2>Tre situazioni tipiche</h2><p>Dialoghi di esempio, abbreviati, sul primo programma che si scrive con Arduino.</p>' + griglia(
        chat("maieutica", "#1f62b3", "<p>Ok, e nel loop cosa devo scrivere?</p>", "<p>Nel loop() dobbiamo mettere in sequenza le azioni per far lampeggiare il LED. […] Come scriveresti le quattro righe di codice (accendi, attendi, spegni, attendi)?</p>", "Maieutica: la sequenza è detta, il codice no."),
        chat("scomposizione", "#7646b4", "<p>dammi il codice</p>", "<p>Il mio compito è guidarti nell’apprendimento. Ti darò uno scheletro e ti chiederò di completare le parti mancanti.</p><pre>int ledPin = 8;\nvoid setup() {\n  // Configurazione ?\n}\nvoid loop() {\n  // Azione ?\n}</pre>", "Scomposizione: una struttura da riempire."),
        chat("feedback", "#237049", "<pre>pinMode(led1, HIGH); delay(1000);</pre>", "<p>C’è un piccolo errore. Ricorda che pinMode() serve a configurare il pin… Quale funzione si usa per accendere o spegnere un’uscita?</p>", "Feedback: l’errore è segnalato, la funzione giusta va trovata.")), ident="esempi") + fascia(
    '<h2>Che cosa si vuole ottenere</h2><p>Obiettivi del progetto, oltre al ripasso della materia.</p>' + griglia(
        scheda("Saper chiedere", "Una buona risposta dipende da una buona domanda. Formulare un problema in modo chiaro serve con le macchine e con le persone."),
        scheda("Usare senza farsi usare", "L’IA come utensile da controllare, non come sostituto delle proprie conoscenze."),
        scheda("Lavorare con il proprio tempo", "Uno spazio in cui tornare sugli argomenti difficili, senza la pressione del gruppo.")), ident="obiettivi", chiara=True) + chiusura(
    "Dal metodo allo strumento", "Guarda i quattro chatbot, lo Studio per i docenti e le modalità di attivazione.", "/didabot/", "Vai a DidaBot")

# ------------------------------------------------------------------ progetti
PROGETTI = apertura("🚀", "Progetti", "L’intelligenza artificiale esce dallo schermo: visione, ragionamento e robotica in un unico sistema.",
    [("#lasermind", "LaserMind"), ("#partita", "Una partita"), ("#classe", "A scuola")]) + fascia(
    '''<div class="grande"><div><h2>LaserMind</h2><p>Si può sfidare un’intelligenza artificiale a indovinare un codice di quattro colori? LaserMind prende un classico gioco di deduzione, sul modello di Bulls and Cows e ispirato a MasterMind™, e lo porta nel mondo fisico.</p>
<p>La webcam guarda il tabellone, <strong>Gemini Robotics-ER</strong> riconosce i pioli e la loro posizione, <strong>Gemini Flash</strong> ragiona sulla mossa successiva e un robot pan-tilt con puntatore laser la indica cella per cella.</p>
<p>È un progetto per i Campionati italiani della Robotica.</p>
<div class="azioni"><a class="bottone" href="/assets/documenti/LaserMind_brochure.pdf">Scarica la brochure (PDF, 2,6 MB)</a><a class="bottone vuoto" href="''' + GH + '''exp-lasermind">Repository (privato)</a></div></div>
<figure><img src="/assets/img/lasermind-partita.webp" alt="Tabellone fisico ripreso dalla webcam, con i mirini verdi sulla riga da leggere, accanto al tabellone ricostruito a schermo"><figcaption>I mirini verdi segnano le quattro posizioni da leggere. A destra, la partita ricostruita.</figcaption></figure></div>''', ident="lasermind") + fascia(
    '''<h2>Il ciclo di una mossa</h2><p>Percepire, ragionare, agire: è l’idea di Embodied AI, un’intelligenza artificiale con un corpo.</p>
<ol class="passi"><li><strong>Vede</strong>La webcam riprende il tabellone e il modello restituisce colore e coordinate di ogni piolo.</li><li><strong>Calcola</strong>Il programma confronta la riga con il codice e assegna i pioli neri e bianchi.</li><li><strong>Ragiona</strong>A ogni turno Gemini riceve un prompt nuovo, con tutta la storia della partita, e propone la mossa.</li><li><strong>Indica</strong>Due servomotori puntano il laser sulla cella giusta. Una calibrazione su quattro punti corregge la prospettiva.</li></ol>
<div style="height:36px"></div><div class="griglia due"><figure><img src="/assets/img/lasermind-lettura.webp" alt="Pannello: colori rilevati verde, rosso, blu, rosso; quattro pioli neri; codice indovinato" loading="lazy" style="max-width:420px"><figcaption>Il pannello mostra i colori letti e il punteggio calcolato.</figcaption></figure>
<figure><img src="/assets/img/lasermind-vittoria.webp" alt="Schermata Hai vinto: codice segreto indovinato al quarto turno" loading="lazy" style="max-width:520px"><figcaption>Una partita vinta dalla persona, al quarto turno.</figcaption></figure></div>''', ident="partita", chiara=True) + fascia(
    '<h2>Quattro modi di giocare</h2><p>Due richiedono soltanto il computer, due il tabellone vero.</p>' + griglia(
        scheda("L’IA indovina, a schermo", "Scegli il codice e guarda come il modello restringe le possibilità."),
        scheda("L’IA indovina, con il robot", "Il laser indica dove mettere i pioli sul tabellone."),
        scheda("Indovini tu, a schermo", "L’IA sceglie il codice e dà il punteggio."),
        scheda("Indovini tu, con la webcam", "Giochi con i pioli veri: il sistema li legge e risponde."))
    + '<div class="nota"><p>Al posto di Gemini si può sfidare il “Signor Knuth”: un algoritmo che trova sempre il codice in cinque mosse al massimo. Il confronto fra i due mostra bene la differenza tra un modello che ragiona sul linguaggio e una procedura esatta.</p></div>') + fascia(
    '<h2>Che cosa si impara</h2><p>LaserMind è pensato per laboratori della secondaria, mostre e attività con maker e FabLab.</p>' + griglia(
        scheda("Logica e deduzione", "Ridurre uno spazio di possibilità a partire da informazioni parziali."),
        scheda("Come lavora un modello", "Il pannello “Pensiero AI” mostra il prompt inviato e i passaggi del ragionamento."),
        scheda("Visione artificiale", "Che cosa vuol dire “vedere” per una macchina, e dove sbaglia."),
        scheda("Robotica", "Arduino, servomotori, calibrazione: dal calcolo al movimento.")), ident="classe", chiara=True) + chiusura(
    "Vuoi vedere LaserMind dal vivo?", "Il progetto si può presentare in una scuola, a una fiera o in un laboratorio.", "/contatti/", "Scrivi a Edoardo")

# ------------------------------------------------------------------ chi sono
CHI = apertura("👋", "Chi sono", "Mi chiamo Edoardo Salza. Ho una laurea in Ingegneria elettronica e una in Lettere, e insegno da oltre vent’anni. Il mio lavoro sull’IA nasce dall’incontro tra questi due mondi.",
    [("#percorso", "Il percorso"), ("#ricerca", "La ricerca"), ("#competenze", "Le competenze"), ("#perche", "Perché DidaBot")]) + fascia(
    '<h2>Il percorso</h2><p>La formazione tecnica mi permette di costruire gli ambienti. Gli studi di linguistica computazionale mi aiutano a capire come una macchina tratta il linguaggio e come si guida un dialogo.</p>' + griglia(
        '<article class="scheda"><h3>Formazione</h3><ul><li><strong>Ingegneria elettronica</strong>, Politecnico di Torino, con una tesi su un codificatore vocale ibrido</li><li><strong>Lettere</strong>, 110 e lode, Università del Piemonte Orientale, con una tesi sull’estrazione di ontologie mediante automi a stati finiti</li><li>Diploma di perito in Elettronica e Telecomunicazioni</li></ul></article>',
        '<article class="scheda"><h3>Insegnamento</h3><ul><li>Dal 2002 negli istituti tecnici e professionali, anche nei corsi serali</li><li>Docente di ruolo dal 2011</li><li>Oggi Sistemi Automatici, Robotica ed Elettronica</li><li>Assistenza didattica e consulenza per i laboratori di linguistica computazionale all’Università del Piemonte Orientale</li></ul></article>',
        '<article class="scheda"><h3>Incarichi</h3><ul><li>Tutor d’aula nei corsi PNRR su machine learning, visione artificiale e chatbot didattici</li><li>Docente formatore nei Summer Camp di Robotica</li><li>Tutor dei docenti neoassunti e nei percorsi di formazione scuola-lavoro</li></ul></article>'), ident="percorso") + fascia(
    '''<h2>La ricerca</h2><p>Fra il 2012 e il 2017 ho lavorato sull’elaborazione del linguaggio naturale e sulla rappresentazione della conoscenza: annotazione semantica di testi italiani, ontologie, semantica cognitiva del movimento.</p>
<ul class="carte"><li><b>2017</b><span><strong>Una proposta di applicazione della semantica cognitiva di Talmy alla didattica dell’italiano nella scuola del primo ciclo con metodo Montessori</strong>Relazione al convegno “Grammatica italiana fra teoria e didattica”, Università di Breslavia</span></li>
<li><b>2015</b><span><strong lang="en">A Cognitive Semantic based Ontology Representing Path Expression Formulas over a Linguistic Metamodel</strong>In “New Horizons in the Study of Motion”, cap. 8, Cambridge Scholars Publishing</span></li>
<li><b>2014</b><span><strong lang="en">Using NooJ for semantic annotation of Italian language corpora in the domain motion: a cognitive grounded approach</strong>Atti di FSMNLP, St Andrews, pp. 72-80, Association for Computational Linguistics</span></li>
<li><b>2014</b><span><strong lang="en">Using NooJ as a System for (Shallow) Ontology Population from Italian Texts</strong>In “Formalising Natural Language with NooJ 2013”, pp. 185-196, Cambridge Scholars Publishing</span></li></ul>''', ident="ricerca", chiara=True) + fascia(
    '<h2>Le competenze</h2>' + griglia(
        scheda("IA e modelli linguistici", "Applicazioni con Gemini e Vertex AI, progettazione di prompt di sistema, chatbot verticali per la didattica."),
        scheda("Didattica digitale", "C, C#, Python, Processing, MATLAB, Scilab e Arduino. Simulatori come Tinkercad, Multisim e LabVIEW. Google Workspace for Education."),
        scheda("Web e cloud", "Applicazioni su Google Cloud e su server Linux. SQL, JSON, XML, e le tecnologie semantiche RDF e OWL.")), ident="competenze") + fascia(
    '<h2>Perché DidaBot</h2>' + griglia(
        scheda("Guardare la classe", "Gli studenti usano già l’IA, spesso come risolutore di esercizi. Il problema è come la usano, non se."),
        scheda("Cambiare il rapporto", "Da strumento a cui delegare a partner con cui ragionare."),
        scheda("Unire tecnica e linguaggio", "La tecnica costruisce l’ambiente, la linguistica guida il dialogo.")), ident="perche", chiara=True) + chiusura(
    "Lavoriamo insieme?", "Collaborazioni, interventi di formazione e progetti con scuole, case editrici ed enti.", "/contatti/", "Contatti")

# ------------------------------------------------------------------ contatti, ebook, privacy
CONTATTI = apertura("✉️", "Contatti", f'Per informazioni, dimostrazioni e collaborazioni: <a href="mailto:{EMAIL}">{EMAIL}</a>') + fascia(
    '<h2>Di che cosa possiamo parlare</h2><p>Bastano due righe per descrivere l’idea.</p>' + griglia(
        scheda("Docenti", "Vuoi provare uno dei quattro chatbot? L’accesso si attiva su richiesta, per un periodo concordato.", altro=prova(classe="")),
        scheda("Scuole", "Una dimostrazione, un chatbot configurato sulla programmazione del docente, una prima sperimentazione in classe con la documentazione per Dirigente e DPO.", altro=posta("DidaBot per la scuola", "Scrivi per la tua scuola")),
        scheda("Enti di formazione", "Corsi per docenti: come funziona l’IA, progettazione di chatbot, prompt, protezione dei dati, valutazione.", altro=posta("Formazione docenti", "Proponi un corso")),
        scheda("Case editrici", "Un chatbot costruito sui contenuti di un testo scolastico, per seguire lo studente capitolo per capitolo. Pubblicazioni sull’IA nella didattica.", altro=posta("Collaborazione editoriale", "Proponi una collaborazione")),
        scheda("Accesso ai materiali", "Applicazioni segnate “su richiesta”, repository privati, documenti per l’Istituto.", altro=posta("Richiesta di accesso", "Chiedi l’accesso")))
    + '<div class="nota"><p>Non inviare per email dati personali di studenti.</p></div>')

EBOOK = apertura("📘", "Creare chatbot educativi con Google Gemini", "Un ebook per docenti che vogliono progettare il proprio tutor, dal metodo didattico alla messa in opera.") + fascia(
    '''<h2>L’indice</h2><ol class="passi" style="margin-top:28px"><li><strong>Chatbot educativi</strong>Teoria, architettura e casi d’uso</li><li><strong>Progettare il tutor</strong>Dal metodo didattico al prompt</li><li><strong>Il tutor in aula</strong>Norme, prompt e uso didattico</li></ol>
<div class="azioni"><span class="stato corso">In preparazione</span></div><div class="nota"><p>L’ebook non è ancora pubblicato. Per essere avvisato all’uscita scrivi a ''' + posta("Ebook chatbot educativi", EMAIL) + ".</p></div>") + chiusura(
    "Intanto, guarda come nasce un prompt", "La pagina di DidaBot mostra i blocchi che compongono le istruzioni di un tutor.", "/didabot/#prompt", "Vedi la struttura")
EBOOK = EBOOK.replace("Per essere avvisato all’uscita", "Per ricevere un avviso all’uscita")

PRIVACY = apertura("🔒", "Privacy di questo sito", "Questa pagina riguarda il sito di presentazione. I chatbot hanno una propria informativa, mostrata prima dell’accesso.") + fascia(f'''
<h2>In breve</h2><p>Il sito è fatto di pagine statiche. Non usa cookie, non ha moduli da compilare, non contiene strumenti di statistica o di pubblicità e non carica caratteri o immagini da altri siti.</p>
<h3 class="gruppo">Chi tratta i dati</h3><p>Il titolare è Edoardo Salza, {EMAIL}.</p>
<h3 class="gruppo">Ospitalità delle pagine</h3><p>Le pagine sono pubblicate con GitHub Pages. Per mostrarle e proteggerle, GitHub riceve e può registrare l’indirizzo IP di chi le visita, secondo la <a href="https://docs.github.com/it/site-policy/privacy-policies/github-general-privacy-statement">propria informativa</a>. I dati possono essere trattati anche fuori dall’Unione europea.</p>
<h3 class="gruppo">Se scrivi un’email</h3><p>Indirizzo e contenuto del messaggio servono solo per risponderti e sono conservati per il tempo necessario allo scambio. La casella è fornita da Google.</p>
<h3 class="gruppo">Collegamenti esterni</h3><p>Alcune applicazioni si aprono su claude.ai e alcuni repository su GitHub. Da quel momento valgono le regole di quei servizi.</p>
<h3 class="gruppo">I tuoi diritti</h3><p>Puoi chiedere di accedere ai tuoi dati, correggerli o cancellarli scrivendo all’indirizzo qui sopra. Puoi anche rivolgerti al Garante per la protezione dei dati personali.</p>
<h3 class="gruppo">E i chatbot?</h3><p>I dati usati da DidaBot sono descritti nella pagina <a href="/didabot/scuole/#dati">DidaBot per le scuole</a>.</p>''')

PAGINE = [
    dict(via="/", sezione="", titolo="IA e Didattica · Edoardo Salza", descrizione="Chatbot didattici maieutici, applicazioni interattive e percorsi per capire l’intelligenza artificiale e insegnarla a scuola.", corpo=HOME),
    dict(via="/didattica-con-ia/", sezione="con-ia", titolo="Didattica con l’IA", descrizione="Materiali interattivi per docenti e studenti, dalla scuola primaria alla secondaria.", corpo=CON_IA),
    dict(via="/applicazioni/", sezione="applicazioni", titolo="Applicazioni", descrizione="Simulatori di logica, esercizi guidati, materiali Montessori e giochi da aprire nel browser.", corpo=APPLICAZIONI),
    dict(via="/didattica-dell-ia/", sezione="dell-ia", titolo="Didattica dell’IA", descrizione="Corsi e presentazioni per capire come funziona l’intelligenza artificiale e insegnarla.", corpo=DELL_IA),
    dict(via="/didabot/", sezione="didabot", titolo="DidaBot", descrizione="Chatbot maieutici per la scuola, DidaBot Studio e il modello per crearne di nuovi.", corpo=DIDABOT),
    dict(via="/didabot/scuole/", sezione="didabot", titolo="DidaBot per le scuole", descrizione="Passi, dati trattati, norme e documenti per un Istituto che valuta DidaBot.", corpo=SCUOLE),
    *[dict(via=f"/didabot/{BOT_VIA[b[2]]}/", sezione="didabot", titolo=f"DidaBot {b[1]}", descrizione=f"{b[1]}: argomenti, chat registrata e richiesta di prova.", corpo=pagina_bot(*b)) for b in BOT],
    dict(via="/progetto/", sezione="didabot", titolo="Il metodo di DidaBot", descrizione="Maieutica, scomposizione, feedback guidato e aderenza al programma.", corpo=METODO),
    dict(via="/progetti/", sezione="progetti", titolo="Progetti", descrizione="LaserMind: Gemini, visione artificiale e un robot laser per un gioco di deduzione.", corpo=PROGETTI),
    dict(via="/chi-sono/", sezione="", titolo="Chi sono", descrizione="Edoardo Salza, ingegnere elettronico, laureato in Lettere e docente.", corpo=CHI),
    dict(via="/contatti/", sezione="", titolo="Contatti", descrizione="Scrivi per dimostrazioni, corsi e collaborazioni.", corpo=CONTATTI),
    dict(via="/ebook/", sezione="con-ia", titolo="Creare chatbot educativi con Google Gemini", descrizione="Un ebook per docenti, in preparazione.", corpo=EBOOK),
    dict(via="/privacy/", sezione="", titolo="Privacy", descrizione="Come il sito tratta i dati di chi lo visita.", corpo=PRIVACY),
]

# indirizzi del vecchio sito
RINVII = {"/home/": "/", "/bot/": "/didabot/", "/risorse/": "/didattica-con-ia/", "/privacy-sicurezza/": "/didabot/scuole/", "/privacy.html": "/privacy/",
          "/collaborazioni/": "/contatti/", "/laboratori/": "/applicazioni/", "/ardututor/": "/didabot/"}
