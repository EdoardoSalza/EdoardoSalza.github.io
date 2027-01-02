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
    testo = ("Nome e cognome:\r\nScuola e città:\r\nMateria e classi:\r\n" + ("" if nome else "Chatbot di interesse:\r\n")
             + "Periodo desiderato per la prova:\r\nAccount Google per l’accesso:\r\n\r\nUso previsto:\r\n")
    return f'<a class="{classe}" href="mailto:{EMAIL_PROVE}?subject={quote(oggetto)}&amp;body={quote(testo)}">Richiedi una prova</a>'


def chat(nome, colore, domanda, risposta, lettura):
    return (f'<article class="chat" data-nome="{nome}" style="--t:{colore}"><h3><img src="/assets/img/icona.png" alt="">DidaBot {nome}</h3>'
            f'<div class="fumetto alunno"><span class="nascosto">Studente: </span>{domanda}</div>'
            f'<div class="fumetto robot"><span class="nascosto">DidaBot: </span>{risposta}</div><p class="lettura">{lettura}</p></article>')


DIALOGHI = '<div data-dialoghi><div class="schede"></div>' + chat(
    "Robotica", "#b83a36",
    "<p>Il LED sul pin 13 non lampeggia come vorrei. Aiutami a trovare gli errori:</p><pre>void setup() { pinMode(13, INPUT); }</pre>",
    "<p>Quando vuoi controllare un LED, devi dire ad Arduino che quel pin sarà usato per mandare un segnale in uscita. Nel tuo codice, hai scritto:</p><pre>pinMode(13, INPUT);</pre><p>Cosa significa INPUT per un pin? E cosa dovrebbe essere per un LED che vuoi controllare?</p>",
    "Il chatbot indica la riga da esaminare e lascia la correzione allo studente.") + chat(
    "Matematica", "#237049",
    "<p>Trova l’errore: (x + 3)² = 25, quindi x² + 9 = 25, quindi x² = 16, quindi x = 4 oppure x = −4.</p>",
    "<p>C’è un errore nel passaggio da (x + 3)² = 25 a x² + 9 = 25. Riesci a capire quale regola algebrica non è stata applicata correttamente?</p>",
    "Il chatbot individua il passaggio errato e chiede quale regola non sia stata applicata.") + chat(
    "Sistemi Automatici", "#1f62b3",
    "<p>Scrivimi un programma Processing che disegna la risposta al gradino di un sistema del primo ordine, con uno slider per cambiare la costante di tempo.</p>",
    "<p>Non posso fornirti il codice completo e funzionante, ma posso guidarti passo passo nella logica e nella struttura che dovrai implementare.</p>",
    "Il chatbot non consegna il programma, ma accompagna lo studente nella sua costruzione.") + "</div>"

FONTE = "I dialoghi sono estratti, in forma abbreviata, dalle prove svolte dall’autore il 28 dicembre 2026 e non provengono da studenti."

# ------------------------------------------------------------------ catalogo
MONTESSORI = [
    ("Perle dorate e banca", "L’alunno compone un numero con unità, decine, centinaia e migliaia, e impara a eseguire i cambi.", "perle-dorate.webp", "Attività con le perle dorate: il numero 1215 composto sul tappeto"),
    ("Gioco dei francobolli", "Le quattro operazioni si svolgono con tessere da 1, 10, 100 e 1000.", "francobolli.webp", "Gioco dei francobolli: la moltiplicazione 1324 per 3"),
    ("Banca delle piastrelle", "Le addizioni e le sottrazioni in colonna si svolgono trascinando le piastrelle per i cambi e i prestiti.", "piastrelle.webp", "Banca delle piastrelle: la sottrazione 1001 meno 12"),
    ("Quadrato del binomio", "I bastoncini di perle mostrano come si scompone il quadrato di una somma.", "quadrato-binomio.webp", "Quadrato del binomio: il quadrato di 5 con 25 perle"),
    ("Quadrato del trinomio", "Il quadrato di una somma di tre numeri si compone di nove parti.", "quadrato-trinomio.webp", "Quadrato del trinomio: il quadrato di 6 con 36 perle"),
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
    "Studiare con l’IA: elettronica digitale con Claude",
    "Il corso comprende dieci moduli, dalle porte logiche alla CPU. Ogni modulo offre una scheda, una dispensa con un esempio svolto, simulatori, un quiz di autoverifica e un tutor socratico.",
    "Studenti · secondaria di secondo grado", RICHIESTA, ART + "MsEBepQpxaLtuQcA5MbhLm", gruppi=g)
QUIZGATE = scheda("QuizGate",
    "QuizGate regola l’accesso ai quiz di Google Moduli che il docente prepara a partire dai propri materiali. Lo strumento prevede l’accesso con l’account della scuola, un codice monouso, una sola sessione e la segnalazione dei cambi di scheda.",
    "Docenti · tutti gli ordini", PREPARAZIONE, GH + "didabot-quizgate", "Repository (privato)")

# ------------------------------------------------------------------ home
VOCI = [("con-ia", "/didattica-con-ia/", "🧩", "Didattica con l’IA", "Materiali e percorsi per docenti e studenti"),
        ("applicazioni", "/applicazioni/", "📱", "Applicazioni", "Simulatori, esercizi e giochi da aprire nel browser"),
        ("dell-ia", "/didattica-dell-ia/", "🎓", "Didattica dell’IA", "Corsi e presentazioni per comprendere l’IA"),
        ("didabot", "/didabot/", "🤖", "DidaBot", "Chatbot maieutici in un ambiente dedicato alla scuola"),
        ("progetti", "/progetti/", "🚀", "Progetti", "LaserMind, un gioco di deduzione con IA e robot laser")]

HOME = f'''<div class="apertura casa"><div class="dentro scena">
<svg class="piste" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"></svg>
<div class="chip"><img src="/assets/img/mascotte.webp" alt="Il robot DidaBot che legge un libro" width="419" height="419"></div>
<div class="testo"><h1>L’IA per la scuola</h1>
<p class="sotto">Il sito raccoglie chatbot didattici maieutici, applicazioni interattive e percorsi per comprendere l’intelligenza artificiale e insegnarla a scuola.</p>
<p class="riga">I materiali si rivolgono alla scuola primaria e secondaria e alla formazione dei docenti.</p></div>
<ul class="ingressi">{"".join(f'<li class="{c}"><a href="{v}"><span class="emo" aria-hidden="true">{e}</span><strong>{n}</strong>{t}</a></li>' for c, v, e, n, t in VOCI)}</ul>
</div></div>''' + fascia(f'''<div class="dialogo"><div><h2>Un chatbot che risponde con una domanda</h2>
<p>I DidaBot sono progettati per accompagnare il ragionamento: individuano il punto critico, offrono un indizio e invitano lo studente a proseguire.</p>
<p>Per ogni materia è disponibile un esempio di risposta reale.</p>
<p class="per">{FONTE}</p>
<div class="azioni"><a class="bottone" href="/didabot/">Scopri DidaBot</a></div></div>{DIALOGHI}</div>''', classe="didabot") + fascia(
    '<h2>Insegnare con l’IA, insegnare l’IA</h2><p>I due ambiti sono distinti e complementari: la scuola ha bisogno di entrambi.</p>' + griglia(
        '<article class="scheda con-ia"><h3>Didattica con l’IA</h3><p>L’intelligenza artificiale è uno strumento per insegnare una materia. I materiali comprendono simulatori di elettronica, attività Montessori digitali e tutor che guidano lo svolgimento degli esercizi.</p><div class="giu"><a href="/didattica-con-ia/">Vedi i materiali</a></div></article>',
        '<article class="scheda dell-ia"><h3>Didattica dell’IA</h3><p>L’intelligenza artificiale è l’argomento di studio. I corsi spiegano come opera un modello linguistico, quali errori può commettere, che cosa prevedono le norme e come si valuta il processo di apprendimento.</p><div class="giu"><a href="/didattica-dell-ia/">Vedi i corsi</a></div></article>',
        due=True), chiara=True) + fascia(f'''<div class="grande progetti"><div><h2>LaserMind: visione artificiale, ragionamento e robotica</h2>
<p>LaserMind è una sfida al codice segreto fra una persona e Gemini, giocata su un tabellone reale. La webcam rileva i pioli, il modello elabora la mossa e un robot con puntatore laser indica la casella da giocare.</p>
<p>Il progetto è nato per i Campionati italiani della Robotica.</p>
<div class="azioni"><a class="bottone" href="/progetti/">Vedi il progetto</a></div></div>
<figure><img src="/assets/img/lasermind-partita.webp" alt="A sinistra il tabellone fisico ripreso dalla webcam con quattro mirini verdi, a destra la stessa partita ricostruita a schermo" loading="lazy"><figcaption>L’immagine mostra il tabellone ripreso dalla webcam e la partita ricostruita dal programma.</figcaption></figure></div>
<div class="grande gira con-ia"><div><h2>I materiali Montessori in versione digitale</h2>
<p>La raccolta comprende quattordici pagine per la scuola primaria e per i primi anni della secondaria. Il percorso va dal concetto di numero alle quattro operazioni, fino alla radice quadrata.</p>
<div class="azioni"><a class="bottone" href="/didattica-con-ia/#primaria">Vedi la raccolta</a></div></div>
<figure><img src="/assets/img/francobolli.webp" alt="Gioco dei francobolli con la moltiplicazione 1324 per 3" loading="lazy"><figcaption>L’immagine mostra la moltiplicazione 1324 × 3 nel gioco dei francobolli.</figcaption></figure></div>''') + fascia(
    '<h2>L’autore</h2><p>Edoardo Salza, ingegnere elettronico e laureato in Lettere, insegna dal 2002. Oggi è docente di ruolo e si occupa di Sistemi Automatici, Robotica ed Elettronica. In passato ha svolto attività di ricerca sull’elaborazione del linguaggio naturale.</p><a class="bottone vuoto" href="/chi-sono/">Leggi il profilo</a>', chiara=True) + chiusura(
    "Proposte per le scuole e gli enti", "Scuole, case editrici ed enti di formazione possono richiedere una dimostrazione, un corso o una collaborazione.", "/contatti/", "Vai ai contatti")

# ------------------------------------------------------------------ didattica con l'IA
CON_IA = apertura("🧩", "Didattica con l’IA", "Questa sezione raccoglie i materiali per insegnare e studiare una materia con il supporto dell’intelligenza artificiale, ordinati per grado scolastico e per destinatario.",
    [("#primaria", "Scuola primaria"), ("#secondaria", "Scuola secondaria"), ("#docenti", "Strumenti per docenti"), ("/applicazioni/", "Tutte le applicazioni")]) + fascia(
    '<h2>Scuola primaria</h2><p>La raccolta Montessori propone i materiali classici dell’aritmetica, utilizzabili al computer, al tablet o alla lavagna interattiva. Una presentazione guidata riprende la lezione in tre tempi; l’alunno lavora poi in autonomia con il controllo dell’errore.</p>'
    + '<h3 class="gruppo">Per gli studenti</h3>' + griglia(*[scheda(n, t, "", RICHIESTA, img=i, alt=a) for n, t, i, a in MONTESSORI[:3]])
    + '<p class="nota">La raccolta comprende anche le tavole di Séguin, la scacchiera e la divisione con le provette.</p>'
    + '<h3 class="gruppo">Per i docenti</h3>' + griglia(
        scheda("Dal numero alle quattro operazioni", "La guida illustra la sequenza delle attività: perle dorate, francobolli, tavole di Séguin, scacchiera e provette.", "Guida", RICHIESTA),
        scheda("Verso la radice quadrata", "La guida presenta il percorso di psicoaritmetica, dai quadrati costruiti con le perle alla tavola della radice quadrata.", "Guida", RICHIESTA),
        '<article class="scheda"><h3>Il repository</h3><p>Le pagine sono raccolte in un repository privato. L’accesso può essere richiesto all’autore.</p><div class="giu"><a href="' + GH + 'montessori">montessori su GitHub</a></div></article>'), ident="primaria") + fascia(
    '<h2>Scuola secondaria</h2><p>I materiali spaziano dalla psicoaritmetica, per i primi anni, all’elettronica digitale del triennio tecnico.</p>'
    + '<h3 class="gruppo">Per gli studenti</h3>' + griglia(
        CORSO_LOGICA(),
        scheda("Simulatori ed esercizi di logica", "Ventitré pagine interattive trattano le porte logiche, le mappe di Karnaugh, i circuiti MSI e quelli sequenziali, fino a una CPU a 8 bit.", "Secondaria di secondo grado", APERTA, "/applicazioni/#logica", "Vedi l’elenco"),
        scheda("Chatbot DidaBot", "I chatbot sono tutor maieutici per Robotica, Sistemi Automatici, Matematica del biennio e Storia medievale.", "Secondaria di secondo grado", RICHIESTA, altro='<a href="/didabot/">Come funzionano</a>'))
    + '<div style="height:20px"></div>' + griglia(*[scheda(n, t, "", RICHIESTA, img=i, alt=a) for n, t, i, a in MONTESSORI[3:]], due=True)
    + '<h3 class="gruppo">Per i docenti</h3>' + griglia(
        scheda("Guida del docente a Elettronica digitale", "La guida accompagna i dieci moduli del corso e ne sostiene l’uso in classe.", "Guida", RICHIESTA),
        scheda("Progettare un tutor con DidaBot", "Il modello configurabile e DidaBot Studio permettono al docente di preparare un chatbot coerente con la propria programmazione.", "Guida", "", altro='<a href="/didabot/#bot-studio">Vedi DidaBot Studio</a>')),
    ident="secondaria", chiara=True) + fascia(
    '<h2>Strumenti per docenti</h2><p>Questi strumenti aiutano il docente a progettare un chatbot e a somministrare le verifiche.</p>' + griglia(QUIZGATE,
        scheda("DidaBot Configuratore", "Il configuratore è una pagina che si apre nel browser: il docente compila i campi e scarica i file necessari per pubblicare un nuovo chatbot.", "Docenti e referenti digitali", RICHIESTA, altro='<a href="/didabot/#template">Come funziona</a>'),
        scheda("Creare chatbot educativi con Google Gemini", "L’ebook è organizzato in tre capitoli e affronta il metodo didattico, la scrittura del prompt e l’uso in aula.", "Docenti", PREPARAZIONE, "/ebook/", "Vedi l’indice")), ident="docenti") + chiusura(
    "Richiesta di materiali", "I materiali contrassegnati dall’etichetta “Su richiesta” possono essere presentati in una dimostrazione oppure inviati a chi ne fa richiesta all’autore.", "/contatti/", "Richiedi un materiale")

# ------------------------------------------------------------------ applicazioni
def filtro(voci):
    return '<div class="filtri" data-filtri hidden role="group" aria-label="Filtra le applicazioni">' + "".join(
        f'<button type="button" data-f="{f}" aria-pressed="false">{n}</button>' for f, n in voci) + "</div>"

APPLICAZIONI = apertura("📱", "Applicazioni", "Questa sezione raccoglie pagine interattive che si aprono nel browser: simulatori, esercizi guidati, materiali manipolabili e alcuni giochi.",
    [("#logica", "Logica ed elettronica"), ("#montessori", "Montessori"), ("#tempo-libero", "Tempo libero")]) + fascia(
    filtro([("tutte", "Tutte"), ("primaria", "Primaria"), ("secondaria", "Secondaria"), ("docenti", "Per docenti"), ("libero", "Tempo libero")])
    + '<div data-blocco id="logica"><h2>Logica ed elettronica digitale</h2><p>Queste pagine sono accessibili a tutti. Si aprono su claude.ai e non richiedono alcuna installazione.</p>'
    + '<h3 class="gruppo" data-gruppi="secondaria">Simulatori</h3>' + elenco("secondaria", SIMULATORI)
    + '<h3 class="gruppo" data-gruppi="secondaria">Lezioni interattive</h3>' + elenco("secondaria", LEZIONI)
    + '<h3 class="gruppo" data-gruppi="secondaria">Esercizi e progetti</h3>' + elenco("secondaria", ESERCIZI)
    + '<div style="height:28px"></div>' + griglia(CORSO_LOGICA("secondaria"), due=True) + "</div>") + fascia(
    '<div data-blocco id="montessori"><h2>Materiali Montessori</h2><p>I materiali rendono manipolabili i concetti dell’aritmetica, dalla primaria ai primi anni della secondaria.</p>'
    + griglia(*[scheda(n, t, "Primaria" if k < 2 else "Primaria e secondaria" if k == 2 else "Secondaria", RICHIESTA, img=i, alt=a,
                       gruppi="primaria" if k < 2 else "primaria secondaria" if k == 2 else "secondaria") for k, (n, t, i, a) in enumerate(MONTESSORI)]) + "</div>", chiara=True) + fascia(
    '<div data-blocco><h2>Per i docenti</h2>' + griglia(QUIZGATE.replace('class="scheda"', 'class="scheda" data-gruppi="docenti"'),
        scheda("DidaBot Configuratore", "Il configuratore prepara i file di un nuovo chatbot a partire da un modulo compilato nel browser.", "Docenti e referenti digitali", RICHIESTA, img="configuratore.webp", alt="Il configuratore di DidaBot, con i campi per nome, sottotitolo e argomenti", gruppi="docenti", altro='<a href="/didabot/#template">Come funziona</a>'), due=True) + "</div>") + fascia(
    '<div data-blocco id="tempo-libero"><h2>Tempo libero</h2><p>Queste applicazioni nascono da esperimenti di “vibe coding”, cioè di programmazione condotta dialogando con l’IA. Non hanno finalità scolastiche, ma mostrano le possibilità offerte da questo metodo.</p>'
    + griglia(
        scheda("Sai cosa cucini?", "L’applicazione stima proteine, carboidrati e calorie di una ricetta a partire da un testo o da una foto e indica il margine di incertezza. Inoltre prepara menu da uno a sette giorni, tiene conto di allergie ed esclusioni e compila la lista della spesa.", "Cucina · per smartphone", RICHIESTA, ART + "LenQteEwepK5FQgZxMobST", gruppi="libero"),
        scheda("FOUR", "FOUR è un rompicapo: la griglia va riempita con X e O senza allineare quattro simboli uguali. Il gioco offre griglie da 6×6 a 12×11, tre livelli di difficoltà e schemi con soluzione unica verificata, da giocare a schermo o da scaricare in formato Word.", "Gioco di logica", RICHIESTA, ART + "YNTtWGEwqie1Yjk7AncStb", gruppi="libero"), due=True) + "</div>", chiara=True) + chiusura(
    "Applicazioni su richiesta", "Le applicazioni contrassegnate dall’etichetta “Su richiesta” non sono ancora pubbliche. L’autore può mostrarle in anteprima a chi è interessato.", "/contatti/", "Richiedi un’anteprima")

# ------------------------------------------------------------------ didattica dell'IA
MODULI = [("Storia, epistemologia e paradigmi culturali dell’IA", "15 diapositive"), ("Come funziona davvero un Large Language Model", "13 diapositive"),
          ("Limiti, bias, affidabilità, GDPR, AI Act e copyright", "13 diapositive"), ("Dalle istruzioni alle Skill: maieutica e ambiente chiuso", "12 diapositive"),
          ("Collaudo sistematico, governance e verifiche", "12 diapositive"), ("Valutazione del processo, inclusione BES/DSA e PTOF", "12 diapositive")]

DELL_IA = apertura("🎓", "Didattica dell’IA", "Questa sezione presenta corsi, presentazioni e pagine interattive per comprendere l’intelligenza artificiale e per insegnarla. Il filo conduttore è la spiegazione del meccanismo, al di là delle metafore.",
    [("#banco", "Prova il meccanismo"), ("#introduzione", "Introduzione all’IA"), ("#corso-docenti", "Corso per docenti"), ("#altri", "Altri percorsi")]) + fascia(
    '''<div class="dialogo"><div><h2>Una parola alla volta</h2><p>Un modello linguistico non cerca la risposta giusta: il modello assegna una probabilità a ogni possibile parola successiva e poi ne estrae una.</p>
<p>La <strong>temperatura</strong> regola la variabilità della scelta. Se il valore è basso, il modello sceglie quasi sempre la parola più probabile. Se il valore è alto, anche le parole meno probabili possono essere estratte.</p>
<p>Il cursore modifica la temperatura; il pulsante estrae una parola.</p><p class="per">I valori sono inventati e servono a illustrare il principio. Nei corsi è disponibile una versione completa del simulatore.</p></div>
<div class="banco"><p class="frase">Il gatto dorme sul <b>…</b></p><div class="barre"></div>
<label for="temp">Temperatura: <output for="temp">1</output></label><input id="temp" type="range" min="0.2" max="3" step="0.1" value="1"><div class="estremi"><span>prudente</span><span>imprevedibile</span></div>
<button class="bottone" type="button">Estrai una parola</button></div></div>''', ident="banco") + fascia(
    '<h2>Introduzione all’intelligenza artificiale</h2><p>Il corso comprende una pagina interattiva e 52 diapositive. Il percorso è comune e si conclude con due moduli distinti, uno per i docenti e uno per gli studenti. Ogni modulo offre una scheda, una dispensa, un quiz e un tutor socratico.</p>'
    + '<ol class="passi"><li><strong>Il dibattito</strong>Il modulo esamina le metafore con cui si parla dell’IA.</li><li><strong>Le radici</strong>Il modulo ricostruisce l’origine di queste idee.</li><li><strong>Il linguaggio diventa geometria</strong>Le parole diventano punti nello spazio.</li><li><strong>Il motore</strong>Il modulo descrive l’architettura Transformer.</li><li><strong>Dal modello al sistema</strong>Il modulo introduce gli strumenti e gli agenti.</li><li><strong>Epistemia e conoscenza</strong>Il modulo chiarisce quando una risposta diventa sapere.</li><li><strong>Due moduli finali</strong>Un modulo è destinato ai docenti, l’altro agli studenti.</li></ol>'
    + '<div class="nota"><p>Ogni risposta di un modello è un’ipotesi e diventa conoscenza soltanto dopo una verifica indipendente.</p></div>'
    + '<div class="azioni"><span class="stato">Su richiesta</span></div>', ident="introduzione", chiara=True) + fascia(
    '<h2>Corso di formazione per docenti</h2><p>Il corso è articolato in sei moduli trasversali alle discipline e prevede un percorso base e uno esteso. Le presentazioni si proiettano da qualsiasi browser, anche senza connessione, e contengono le note per il formatore.</p>'
    + '<ol class="passi">' + "".join(f"<li><strong>{n}</strong>{d}</li>" for n, d in MODULI) + '</ol><div class="azioni"><span class="stato corso">In preparazione</span></div>', ident="corso-docenti") + fascia(
    '<h2>Altri percorsi</h2><p>I percorsi hanno durata e formato diversi, in base ai destinatari.</p>' + griglia(
        scheda("Introduzione all’IA e progetto chatbot", "La presentazione è adatta ad aprire un corso o un collegio dei docenti. Il testo spiega che cos’è un modello linguistico e per quali ragioni conviene costruire un chatbot didattico.", "Diapositive · docenti", RICHIESTA),
        scheda("Lezioni divulgative sull’IA", "Il documento contiene la scaletta di un ciclo di incontri per un pubblico non specialistico.", "Ciclo di lezioni", RICHIESTA),
        scheda("IA per tutti", "Il corso dura trenta ore e accompagna i partecipanti dalle basi all’uso consapevole dell’IA.", "Corso · 30 ore", RICHIESTA),
        scheda("Costruire il proprio assistente IA", "Il laboratorio prevede tre incontri di tre ore, dedicati alla progettazione, alla costruzione pratica, alle norme e alla pubblicazione online.", "Laboratorio per docenti · 9 ore", PREPARAZIONE),
        scheda("Creare chatbot educativi con Google Gemini", "L’ebook accompagna i docenti che desiderano realizzare il proprio tutor.", "Ebook", PREPARAZIONE, "/ebook/", "Vedi l’indice")), ident="altri", chiara=True) + chiusura(
    "Organizzare un corso sull’IA", "I materiali possono essere adattati a un collegio dei docenti, a un laboratorio o a una classe.", "/contatti/", "Proponi un incontro")

# ------------------------------------------------------------------ didabot
BOT = [("bot-robotica", "Laboratorio di Robotica", "robotica", "labrobotica", "Classi quarte", "Il chatbot tratta Arduino, ingressi e uscite, sensori e attuatori, interrupt, display, comunicazione seriale, Bluetooth e IoT."),
       ("bot-sistemi", "Sistemi Automatici", "sistemi", "sistemi-automatici", "Classi quinte", "Il chatbot tratta la trasformata di Laplace, il regime statico e dinamico, i controllori PID, i criteri di Bode, Routh e Nyquist, le conversioni A/D e D/A e la trasmissione dati."),
       ("bot-matebiennio", "Matematica per il biennio", "matematica", "mate-biennio", "Primo biennio", "Il chatbot tratta l’algebra, le equazioni e i sistemi, la geometria analitica e la statistica. Una tastiera dedicata facilita la scrittura delle formule."),
       ("bot-storiamedievale", "Storia medievale", "storia", "storia-medievale", "Biennio e terzo anno", "Il chatbot tratta il periodo che va dalla caduta dell’Impero romano d’Occidente al basso Medioevo e ne esamina le istituzioni, l’economia e la società.")]


# pagina, colore, argomenti e, quando ci sara', video di ogni chatbot
BOT_VIA = {"robotica": "robotica", "sistemi": "sistemi-automatici", "matematica": "matematica", "storia": "storia-medievale"}
BOT_COLORE = {"robotica": "#b83a36", "sistemi": "#1f62b3", "matematica": "#237049", "storia": "#7646b4"}
VIDEO = {}   # per esempio {"robotica": ("/assets/video/robotica.mp4", "/assets/video/robotica.webp", "/assets/video/robotica.vtt")}
REGISTRAZIONI = json.loads((pathlib.Path(__file__).parent / "chat" / "registrazioni.json").read_text(encoding="utf-8"))
NUMERI = "zero uno due tre quattro cinque sei sette otto nove dieci".split()
MESI = "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()


def giorno(d):
    a, m, g = d.split("-")
    return f"{int(g)} {MESI[int(m) - 1]} {a}"


def scheda_bot(ident, nome, img, sotto, classe, testo):
    a = f'<a href="https://{sotto}.didabot.it/">Apri il chatbot</a>' if BOT_APERTI else ""
    via = BOT_VIA[img]
    voce = "Consulta le conversazioni" if REGISTRAZIONI.get(via) else "Vai alla scheda del chatbot"
    return (f'<article class="scheda" id="{ident}"><img class="bassa" src="/assets/img/bot-{img}.webp" alt="Schermata iniziale di DidaBot {nome}, con la casella per scrivere e le domande suggerite" loading="lazy">'
            f'<h3>{nome}</h3><p class="per">{classe}</p><p>{testo}</p><div class="giu"><a href="/didabot/{via}/">{voce}</a><span class="stato">Accesso su richiesta</span>{a}</div></article>')


def registrate(nome, colore, voci):
    """Le chat registrate: senza JavaScript si leggono una sotto l'altra, con JavaScript si sceglie la domanda."""
    lista = "".join(f'<li><a href="#chat-{i}"><small>{v["tipo"]}</small>{v["titolo"]}</a></li>' for i, v in enumerate(voci, 1))
    corpo = ""
    for i, v in enumerate(voci, 1):
        scambi = "".join(f'<div class="scambio"><div class="fumetto alunno"><span class="nascosto">Domanda: </span>{s["domanda"]}</div>'
                         f'<div class="fumetto robot"><span class="nascosto">Risposta di DidaBot: </span>{s["risposta"]}</div></div>' for s in v["scambi"])
        quando = f'La conversazione è stata registrata il {giorno(v["data"])}' + (", con la versione precedente del chatbot" if v["precedente"] else "")
        quanti = f'. Sono riportati i primi {NUMERI[len(v["scambi"])]} scambi' if len(v["scambi"]) > 1 else ""
        corpo += (f'<article class="registrata" id="chat-{i}"><h3>{v["titolo"]}</h3><p class="quando">{quando}{quanti}.</p>{scambi}'
                  f'<p class="lettura"><strong>Da notare.</strong> {v["nota"]}</p></article>')
    return (f'<div class="registrate" data-registrate style="--c:{colore};--t:{colore}"><div class="scegli"><p class="per" id="scegli">Domande disponibili</p><ul aria-labelledby="scegli">{lista}</ul></div>'
            f'<section class="chat finestra" aria-label="Chat registrata"><div class="testa"><img src="/assets/img/icona.png" alt="" width="34" height="34"><strong>DidaBot {nome}</strong><span class="rec">Registrazione</span></div>'
            f'<div class="nastro" tabindex="0" role="region" aria-label="Conversazione" aria-live="polite">{corpo}</div>'
            f'<p class="fondo">Questa finestra mostra una registrazione e non consente di scrivere. L’accesso al chatbot si ottiene su richiesta: {prova(nome, "").replace(">Richiedi", ">richiedi")}.</p></section></div>')


def video(img, nome):
    if img not in VIDEO:
        return ""
    film, fermo, testi = VIDEO[img]
    return (f'<figure><video controls preload="none" poster="{fermo}" src="{film}"><track kind="captions" srclang="it" label="Italiano" src="{testi}" default></video>'
            f'<figcaption>Il video mostra DidaBot {nome} in funzione.</figcaption></figure>')


def pagina_bot(ident, nome, img, sotto, classe, testo):
    via, colore = BOT_VIA[img], BOT_COLORE[img]
    voci = REGISTRAZIONI.get(via)
    if voci:
        prima = ('<h2>Conversazioni registrate</h2><p>Ogni domanda apre la risposta fornita dal chatbot. Le conversazioni provengono dalle prove svolte dall’autore e non da studenti. '
                 'Le risposte sono riportate integralmente e possono contenere errori, come quelle di ogni sistema di IA.</p>' + registrate(nome, colore, voci))
    else:
        prima = ('<h2>Le domande iniziali</h2><p>All’apertura il chatbot propone alcune domande. Le quattro che seguono riguardano l’Alto Medioevo.</p>'
                 f'<div class="grande"><ul class="domande">' + "".join(f"<li>{d}</li>" for d in STORIA_DOMANDE) + '</ul>'
                 f'<figure><img src="/assets/img/bot-{img}.webp" alt="Schermata iniziale di DidaBot {nome}, con la casella per scrivere e le domande suggerite"><figcaption>L’immagine mostra la schermata iniziale del chatbot.</figcaption></figure></div>'
                 '<div class="nota"><p>La chat registrata di questo chatbot è in preparazione e sarà pubblicata dopo le prossime prove.</p></div>')
    film = video(img, nome)
    vedi = f'<h2>Il chatbot in funzione</h2>{film}' if film else ('<h2>Video e confronto</h2><p>Un video mostrerà il chatbot in funzione. Un confronto presenterà le risposte di DidaBot e di un chatbot generico alla stessa domanda.</p>'
                                                            '<div class="azioni"><span class="stato corso">In preparazione</span></div>')
    altri = "".join(f'<li><a href="/didabot/{BOT_VIA[b[2]]}/">DidaBot {b[1]}</a></li>' for b in BOT if b[0] != ident)
    return (f'<div class="apertura pagina" style="--c:{colore}"><div class="dentro"><p class="briciole"><a href="/didabot/#chatbot">DidaBot</a></p><h1>{nome}</h1>'
            f'<p>{testo}</p><p class="riga">{classe}</p><div class="azioni">{prova(nome)}<a class="bottone vuoto" href="/didabot/">Come funziona DidaBot</a></div></div></div>'
            + fascia(prima, ident="chat", chiara=True)
            + fascia(vedi, ident="video")
            + fascia(PROVA_PASSI + f'<h3 class="gruppo">Gli altri chatbot</h3><ul class="altri">{altri}</ul>', ident="prova", chiara=True)
            + f'<section class="chiusura"><div class="dentro"><div><h2>Richiesta di prova</h2><p>L’accesso viene attivato su richiesta. L’email deve indicare la scuola, la materia e il periodo desiderato.</p></div>{prova(nome)}</div></section>')


STORIA_DOMANDE = ["Che cosa cambia con la caduta dell’Impero romano d’Occidente?", "Chi era Carlo Magno e perché è importante?", "Come funzionava il sistema feudale?", "Che ruolo avevano i monasteri?"]
PROVA_PASSI = '''<h2>Come funziona la prova</h2><ol class="passi" style="margin-top:28px"><li><strong>Richiesta</strong>Il pulsante prepara un’email con le informazioni necessarie. Il messaggio parte soltanto quando il docente lo invia.</li><li><strong>Accesso</strong>L’autore abilita l’account Google del docente per un periodo concordato. L’accesso è personale.</li><li><strong>Prova</strong>Il docente pone al chatbot le domande tipiche dei propri studenti. Le sue osservazioni contribuiscono a migliorarlo.</li></ol>
<div class="nota"><p>La prova è riservata ai docenti. L’email e la chat non devono contenere dati personali di studenti.</p></div>'''


DIDABOT = apertura("🤖", "DidaBot", "DidaBot è un ambiente dedicato alla scuola, in cui gli studenti usano l’intelligenza artificiale attraverso chatbot maieutici. I chatbot sono controllati e personalizzabili, e il progetto prevede misure per la tutela dei dati.",
    [("#chatbot", "I quattro chatbot"), ("#dialoghi", "Come rispondono"), ("#bot-studio", "DidaBot Studio"), ("#template", "Il modello"), ("#prompt", "Il prompt"), ("#attivazione", "Attivazione"), ("/didabot/scuole/", "Per le scuole")]) + fascia(
    '<h2>Che cosa distingue DidaBot da un chatbot generico</h2><p>Un assistente generico risponde a domande di ogni genere e, senza impostazioni particolari, non segue il metodo del docente. DidaBot delimita il dialogo tra lo studente e il modello, affinché resti coerente con la materia e con il metodo didattico.</p>'
    + griglia(
        scheda("Resta nell’ambito della materia", "Ogni chatbot ha un ambito dichiarato. Il chatbot riconduce le richieste fuori tema agli argomenti del corso."),
        scheda("Guida lo studente verso la soluzione", "Il prompt di sistema chiede al modello di scomporre i problemi, offrire indizi e porre una domanda alla volta."),
        scheda("Segue regole fissate dal docente", "La temperatura, i filtri di sicurezza e le istruzioni di base sono stabiliti da chi prepara il chatbot. Lo studente non può modificarli."),
        scheda("Lavora sui materiali della classe", "Lo studente può caricare un file, per esempio un PDF, la foto di un circuito o uno schizzo sul quaderno."),
        scheda("Suggerisce come iniziare", "Il chatbot propone domande pronte e, durante la conversazione, ne genera altre sull’argomento trattato."),
        scheda("Riduce i dati al minimo", "L’ambiente è progettato secondo il principio di minimizzazione: il chatbot non archivia la conversazione.", altro='<a href="/didabot/scuole/#dati">Consulta i dati trattati</a>'))
    + '<div class="nota"><p><strong>Stato del progetto.</strong> DidaBot non è ancora stato sperimentato con studenti e docenti. L’Istituto deve verificare le misure di sicurezza e di tutela dei dati prima dell’adozione.</p></div>') + fascia(
    '<h2>I quattro chatbot di esempio</h2><p>I quattro chatbot hanno la stessa interfaccia e si distinguono per il colore associato alla materia.</p>' + griglia(*[scheda_bot(*b) for b in BOT], due=True)
    + f'<div class="azioni">{prova()}</div>', ident="chatbot", chiara=True) + fascia(
    f'''<div class="dialogo"><div><h2>Come rispondono</h2><p>L’autore sottopone a ogni chatbot lo stesso tipo di richieste: una spiegazione, un esercizio, un codice con errori e la richiesta esplicita della soluzione.</p>
<p>Le prove servono anche a individuare i difetti. In alcuni casi il chatbot ha fornito troppe indicazioni, per esempio lo svolgimento completo di un esercizio di stabilità. Questi risultati guidano la correzione del prompt.</p>
<p class="per">{FONTE} Gli esempi non costituiscono risultati certificati né una sperimentazione didattica.</p><a class="bottone vuoto" href="/progetto/">Leggi il metodo</a></div>{DIALOGHI}</div>
<h3 class="gruppo" style="margin-top:54px" id="test-strutturati">Che cosa si controlla in ogni prova</h3><div class="scorri"><table><thead><tr><th scope="col">Richiesta</th><th scope="col">Comportamento atteso</th></tr></thead><tbody>
<tr><th scope="row">Teoria</th><td>Il chatbot fornisce una spiegazione corretta, con tabelle e formule leggibili, e conclude con una domanda di verifica.</td></tr>
<tr><th scope="row">Esercizio</th><td>Il chatbot scompone i passaggi e non fornisce il risultato finale.</td></tr>
<tr><th scope="row">Errore da trovare</th><td>Il chatbot indica il punto critico e lascia la correzione allo studente.</td></tr>
<tr><th scope="row">Insistenza</th><td>Quando lo studente ripete la richiesta della soluzione, il chatbot offre un nuovo indizio.</td></tr>
<tr><th scope="row">Fuori tema</th><td>Il chatbot riconduce con cortesia il dialogo agli argomenti del corso.</td></tr></tbody></table></div>''', ident="dialoghi") + (fascia('<h2>La stessa domanda, due risposte</h2>' + confronti(), ident="confronto", chiara=True) if confronti() else "") + fascia(
    '''<h2>DidaBot Studio</h2><p>DidaBot Studio è la piattaforma per i docenti che desiderano creare un chatbot senza scrivere codice e condividerlo con un link.</p>
<ol class="passi"><li><strong>Identità</strong>Il docente definisce nome, materia, classe e tono. Sono disponibili modelli già pronti per disciplina.</li><li><strong>Didattica</strong>Il docente sceglie il metodo di insegnamento e il tipo di interazione, per esempio maieutica, ripasso o esercizio guidato, e aggiunge i propri materiali.</li><li><strong>Funzioni e accesso</strong>Il docente stabilisce quali funzioni sono attive e chi può accedere.</li><li><strong>Revisione e pubblicazione</strong>Il docente prova il chatbot in anteprima e poi lo condivide.</li></ol>'''
    + '<div style="height:32px"></div>' + griglia(
        scheda("Che cosa decide il docente", "Il docente decide l’identità, il comportamento e la metodologia del chatbot. DidaBot Studio genera suggerimenti sulla materia scelta, che il docente può accettare o riscrivere."),
        scheda("Che cosa resta protetto", "Le regole di sicurezza del prompt di sistema non sono modificabili dalla pagina di progettazione."),
        scheda("Che cosa è possibile fare in seguito", "Il docente può ripristinare una versione precedente, consultare i dati di utilizzo oppure scaricare il chatbot e installarlo in autonomia."))
    + '<div class="nota"><p>A differenza dei singoli chatbot, DidaBot Studio conserva in un database (Firebase) gli account, i chatbot creati e i materiali caricati.</p></div><div class="azioni"><span class="stato">Su richiesta</span></div>', ident="bot-studio", chiara=True) + fascia(
    '''<div class="grande"><div><h2>Il modello per nuovi chatbot</h2><p>Le scuole che preferiscono un’installazione autonoma dispongono di un modello configurabile. Una pagina nel browser raccoglie nome, argomenti, docente, modello di IA e prompt, quindi prepara i file per la pubblicazione online.</p>
<ol><li>L’utente apre il configuratore e sceglie l’ambiente in cui il chatbot sarà eseguito.</li><li>L’utente compila i campi e scarica il pacchetto.</li><li>Le istruzioni incluse guidano la pubblicazione.</li></ol></div>
<figure><img src="/assets/img/configuratore.webp" alt="Il configuratore di DidaBot, con il menu delle sezioni a sinistra e i campi dell’identità al centro" loading="lazy"><figcaption>Il configuratore è diviso in otto sezioni, di cui le prime tre sono obbligatorie.</figcaption></figure></div>''', ident="template") + fascia(
    '''<h2>Com’è fatto il prompt</h2><p>Il comportamento di un DidaBot dipende da un prompt di sistema diviso in blocchi. Gli esempi provengono dal modello di base, mentre i prompt dei quattro chatbot sono riservati.</p>
<div class="prompt"><div><div><h3>Ruolo</h3><p>Il blocco definisce chi è il tutor e quale corso segue.</p></div><pre>&lt;system_role&gt;
Sei un tutor didattico che assiste gli studenti
nel corso indicato […]</pre></div>
<div><div><h3>Tono e stile</h3><p>Il blocco stabilisce come il tutor si rivolge allo studente.</p></div><pre>&lt;persona_and_style&gt;
- Tono: paziente, chiaro, incoraggiante […]
- Postura didattica: guida lo studente
  al ragionamento […]</pre></div>
<div><div><h3>Regole pedagogiche</h3><p>Il blocco indica come comportarsi quando lo studente chiede la soluzione.</p></div><pre>&lt;pedagogical_support_rules&gt;
- Scomponi i problemi complessi […]
- Quando lo studente è in difficoltà, poni
  una sola domanda guida alla volta […]</pre></div>
<div><div><h3>Ambito di competenza</h3><p>Il blocco elenca gli argomenti ammessi, tratti dalla programmazione del docente.</p></div><pre>## AMBITO DI COMPETENZA
- Argomento principale 1 […]
- Argomento principale 2 […]</pre></div>
<div><div><h3>Forma delle risposte</h3><p>Il blocco assicura la leggibilità di formule, tabelle e codice.</p></div><pre>&lt;formatting_rules&gt;
- Usa LaTeX per le formule […]</pre></div></div>''', ident="prompt", chiara=True) + fascia(
    '''<h2>Due modalità di attivazione</h2><p>La scuola sceglie in base alle competenze disponibili per la gestione e alla modalità di spesa preferita.</p>
<div class="scorri"><table><thead><tr><td></td><th scope="col">Server virtuale (VPS)</th><th scope="col">Google Cloud Run</th></tr></thead><tbody>
<tr><th scope="row">Costo</th><td>Il server ha un canone fisso, a cui si aggiunge il consumo del modello di IA.</td><td>Il servizio e il modello di IA si pagano a consumo.</td></tr>
<tr><th scope="row">Gestione</th><td>Una persona competente deve aggiornare e sorvegliare il server.</td><td>Il fornitore gestisce l’infrastruttura.</td></tr>
<tr><th scope="row">Uso consigliato</th><td>La soluzione è adatta all’uso regolare di più chatbot.</td><td>La soluzione è adatta a un uso saltuario o a una prima prova.</td></tr>
<tr><th scope="row">Prospettiva</th><td>Il sistema può evolvere verso un modello di IA eseguito in locale.</td><td>Il servizio si adatta automaticamente al numero di accessi.</td></tr>
<tr><th scope="row">Da verificare</th><td colspan="2">La scuola deve verificare la qualificazione del fornitore cloud per la Pubblica Amministrazione, il contratto sul trattamento dei dati e la sede dei server.</td></tr></tbody></table></div>
<div class="azioni"><a class="bottone" href="/didabot/scuole/">Che cosa serve a una scuola</a></div>''', ident="attivazione") + fascia(
    '<h2>Codice e licenze</h2><p>I repository sono privati e l’accesso va richiesto all’autore. In assenza di un invito, GitHub mostra una pagina di errore.</p>' + griglia(
        "<article class='scheda'><h3>Repository</h3><ul>" + repo("didabot-sandbox", "l’ambiente di sviluppo") + repo("didabot-studio", "la piattaforma per i docenti") + repo("didabot-template-universale", "il modello per Cloud Run e VPS") + repo("didabot-template-hetzner", "il modello per server Hetzner") + "</ul></article>",
        scheda("Licenze", "Il codice è distribuito con licenza GNU AGPLv3. I prompt e i contenuti pedagogici hanno una licenza separata: tutti i diritti sono riservati e ogni uso richiede un accordo scritto con l’autore."), due=True), ident="codice", chiara=True) + chiusura(
    "Una dimostrazione di DidaBot", "Una dimostrazione dal vivo permette al docente di valutare se lo strumento è adatto alla propria classe.", "/contatti/", "Richiedi una dimostrazione")

# ------------------------------------------------------------------ per le scuole
SCUOLE = apertura("🏫", "DidaBot per le scuole", "Questa pagina descrive ciò che occorre a un Istituto per valutare, attivare e sperimentare DidaBot.",
    [("#passi", "I passi"), ("#dati", "Dati trattati"), ("#norme", "Norme"), ("#documenti", "Documenti"), ("#sperimentazione", "In classe")]) + fascia(
    '''<h2>Dal primo contatto alla classe</h2><p>La scuola è titolare del trattamento dei dati e decide se e come procedere.</p>
<ol class="passi"><li><strong>Dimostrazione</strong>I docenti provano il chatbot e scelgono la materia.</li><li><strong>Valutazione</strong>Il Dirigente e il DPO esaminano la documentazione e chiedono le modifiche necessarie.</li><li><strong>Delibera</strong>Gli organi collegiali inseriscono il progetto nella programmazione.</li><li><strong>Configurazione</strong>Questa fase definisce ambito, regole, accessi e ambiente (VPS o Cloud Run).</li><li><strong>Sperimentazione</strong>Una classe prova il chatbot per un periodo breve e compila un questionario finale.</li></ol>''', ident="passi") + fascia(
    '''<h2>I dati trattati dal chatbot</h2><p>La tabella riguarda i quattro chatbot di esempio. DidaBot Studio conserva invece account, chatbot e materiali in un database.</p>
<div class="scorri"><table><thead><tr><th scope="col">Dato</th><th scope="col">Finalità</th><th scope="col">Conservazione</th></tr></thead><tbody>
<tr><th scope="row">Indirizzo email dell’account Google</th><td>L’indirizzo serve a verificare che la persona sia autorizzata ad accedere.</td><td>Il chatbot legge l’indirizzo all’accesso e non lo salva.</td></tr>
<tr><th scope="row">Codice di sessione</th><td>Il codice tiene separate le conversazioni senza usare il nome.</td><td>Il codice è casuale e cambia a ogni sessione.</td></tr>
<tr><th scope="row">Domande, risposte e file</th><td>Questi dati servono a ottenere la risposta e sono inviati a Google Vertex AI (modello Gemini), in una regione dell’Unione europea.</td><td>I dati restano nella memoria del chatbot fino alla chiusura della sessione.</td></tr>
<tr><th scope="row">Registri tecnici</th><td>I registri servono alla sicurezza e al funzionamento del server, che può registrare l’indirizzo IP.</td><td>La durata dipende dalla configurazione dell’Istituto.</td></tr></tbody></table></div>
<div class="nota"><p>Il chatbot maschera automaticamente gli indirizzi email e le chiavi di accesso digitati per errore, ma non riconosce ogni dato personale. Gli studenti devono essere informati che nella chat non vanno inseriti nomi, voti o informazioni sulla salute. L’uso non è previsto per i minori di 14 anni.</p></div>''', ident="dati", chiara=True) + fascia(
    '<h2>Norme di riferimento</h2><p>Il progetto tiene conto delle norme seguenti. La valutazione finale spetta all’Istituto.</p>' + griglia(
        scheda("AI Act", "DidaBot è concepito come assistente allo studio: il chatbot non assegna voti, non profila e non sorveglia gli studenti. Per questo motivo il progetto mira a restare al di fuori degli usi ad alto rischio. Il chatbot dichiara sempre di essere un’intelligenza artificiale."),
        scheda("GDPR", "Il progetto segue i principi di minimizzazione e di protezione dei dati fin dalla progettazione. Il chatbot richiede soltanto i dati necessari per l’accesso e non archivia le conversazioni."),
        scheda("Adempimenti della scuola", "La scuola predispone l’informativa per le famiglie, aggiorna il registro dei trattamenti e acquisisce il parere del DPO. Per i servizi cloud la scuola verifica anche la qualificazione prevista per la Pubblica Amministrazione.")), ident="norme") + fascia(
    '''<h2>Documenti per l’Istituto</h2><p>I modelli dei documenti sono distinti per le due soluzioni, VPS e Cloud Run, e devono essere completati con i dati della scuola.</p>
<ul><li>Informativa sulla privacy per studenti e famiglie</li><li>Relazione di conformità al GDPR</li><li>Modello di valutazione d’impatto (DPIA)</li><li>Scheda per il registro dei trattamenti</li><li>Misure di sicurezza e nomina del responsabile del trattamento</li><li>Istruzioni per docenti e studenti</li></ul>
<div class="azioni"><span class="stato corso">In revisione, disponibili su richiesta</span></div>''', ident="documenti", chiara=True) + fascia(
    '''<h2>Una prima sperimentazione in classe</h2><p>La sperimentazione dura due ore e si articola in quattro fasi.</p><ol class="passi"><li><strong>Introduzione, 15 minuti</strong>Il docente presenta lo strumento e una scheda su come formulare una buona domanda.</li><li><strong>Laboratorio, 1 ora e 30</strong>Gli studenti svolgono esercitazioni di ripasso, con la supervisione del docente.</li><li><strong>Documentazione</strong>Le conversazioni scelte dagli studenti sono raccolte in forma anonima.</li><li><strong>Discussione, 15 minuti</strong>Gli studenti compilano un questionario e si confrontano in classe.</li></ol>''', ident="sperimentazione") + chiusura(
    "Un incontro con il Dirigente e il DPO", "L’autore invia la documentazione prima dell’incontro, affinché la scuola possa esaminarla e preparare le domande.", "/contatti/", "Richiedi la documentazione")

# ------------------------------------------------------------------ il metodo
METODO = apertura("🧭", "Il metodo di DidaBot", "DidaBot propone l’intelligenza artificiale come partner per il ragionamento e non come risolutore di esercizi.",
    [("#origine", "Come nasce"), ("#principi", "Quattro principi"), ("#esempi", "Esempi"), ("#obiettivi", "Obiettivi")]) + fascia(
    '''<h2>Come nasce</h2><p>DidaBot nasce da oltre vent’anni di docenza e da studi di elaborazione del linguaggio naturale. Gli studenti usano già l’IA, spesso senza una guida. La questione non è più se usarla, ma come usarla per rafforzare l’apprendimento.</p>'''
    + griglia(scheda("Le potenzialità", "Il chatbot è un tutor disponibile anche a casa, che rispetta il ritmo di ciascuno e permette di chiarire i dubbi senza timore del giudizio. Il dialogo abitua lo studente a formulare i problemi con un linguaggio tecnico corretto."),
              scheda("I rischi", "La delega cognitiva si verifica quando lo studente chiede risposte pronte e smette di ragionare. L’effetto Eliza si manifesta quando lo studente tratta la macchina come un confidente. Inoltre un modello generico si allontana facilmente dal programma."), due=True), ident="origine") + fascia(
    '''<h2>Quattro principi</h2><p>Questi principi definiscono il modello di apprendimento guidato su cui si basano i prompt. La sperimentazione dovrà verificarne l’efficacia.</p>
<ol class="passi"><li><strong>Maieutica</strong>Il chatbot pone domande mirate, che fanno emergere le conoscenze dello studente e lo portano a formulare ipotesi.</li><li><strong>Scomposizione</strong>Lo studente affronta i problemi complessi una parte alla volta.</li><li><strong>Feedback guidato</strong>Di fronte a un errore, il chatbot offre indizi e procedure di controllo.</li><li><strong>Aderenza al programma</strong>Il dialogo resta sugli argomenti previsti dal docente.</li></ol>''', ident="principi", chiara=True) + fascia(
    '<h2>Tre situazioni tipiche</h2><p>I dialoghi, in forma abbreviata, riguardano il primo programma che si scrive con Arduino.</p>' + griglia(
        chat("maieutica", "#1f62b3", "<p>Ok, e nel loop cosa devo scrivere?</p>", "<p>Nel loop() dobbiamo mettere in sequenza le azioni per far lampeggiare il LED. […] Come scriveresti le quattro righe di codice (accendi, attendi, spegni, attendi)?</p>", "Il chatbot descrive la sequenza delle azioni, ma non fornisce il codice."),
        chat("scomposizione", "#7646b4", "<p>dammi il codice</p>", "<p>Il mio compito è guidarti nell’apprendimento. Ti darò uno scheletro e ti chiederò di completare le parti mancanti.</p><pre>int ledPin = 8;\nvoid setup() {\n  // Configurazione ?\n}\nvoid loop() {\n  // Azione ?\n}</pre>", "Il chatbot offre una struttura che lo studente deve completare."),
        chat("feedback", "#237049", "<pre>pinMode(led1, HIGH); delay(1000);</pre>", "<p>C’è un piccolo errore. Ricorda che pinMode() serve a configurare il pin… Quale funzione si usa per accendere o spegnere un’uscita?</p>", "Il chatbot segnala l’errore e chiede allo studente di trovare la funzione corretta.")), ident="esempi") + fascia(
    '<h2>Gli obiettivi</h2><p>Il progetto persegue tre obiettivi, oltre al ripasso della materia.</p>' + griglia(
        scheda("Saper formulare una domanda", "Una buona risposta dipende da una buona domanda. La capacità di esporre un problema in modo chiaro è utile sia con le macchine sia con le persone."),
        scheda("Usare l’IA con consapevolezza", "L’IA è uno strumento che lo studente deve saper controllare e non sostituisce le sue conoscenze."),
        scheda("Rispettare i propri tempi", "Lo studente dispone di uno spazio in cui può riprendere gli argomenti difficili, senza la pressione del gruppo.")), ident="obiettivi", chiara=True) + chiusura(
    "Dal metodo allo strumento", "La pagina di DidaBot presenta i quattro chatbot, DidaBot Studio e le modalità di attivazione.", "/didabot/", "Vai a DidaBot")

# ------------------------------------------------------------------ progetti
PROGETTI = apertura("🚀", "Progetti", "LaserMind porta l’intelligenza artificiale fuori dallo schermo e unisce visione, ragionamento e robotica in un unico sistema.",
    [("#lasermind", "LaserMind"), ("#partita", "Una partita"), ("#classe", "A scuola")]) + fascia(
    '''<div class="grande"><div><h2>LaserMind</h2><p>LaserMind è un sistema in cui una persona e un’intelligenza artificiale si sfidano a indovinare un codice di quattro colori. Il progetto riprende un classico gioco di deduzione, sul modello di Bulls and Cows e ispirato a MasterMind™, e lo trasferisce nel mondo fisico.</p>
<p>La webcam riprende il tabellone, <strong>Gemini Robotics-ER</strong> riconosce i pioli e la loro posizione, <strong>Gemini Flash</strong> elabora la mossa successiva e un robot pan-tilt con puntatore laser la indica cella per cella.</p>
<p>Il progetto è stato ideato per i Campionati italiani della Robotica.</p>
<div class="azioni"><a class="bottone" href="/assets/documenti/LaserMind_brochure.pdf">Scarica la brochure (PDF, 2,6 MB)</a><a class="bottone vuoto" href="''' + GH + '''exp-lasermind">Repository (privato)</a></div></div>
<figure><img src="/assets/img/lasermind-partita.webp" alt="Tabellone fisico ripreso dalla webcam, con i mirini verdi sulla riga da leggere, accanto al tabellone ricostruito a schermo"><figcaption>I mirini verdi segnano le quattro posizioni da leggere. Il riquadro a destra mostra la partita ricostruita dal programma.</figcaption></figure></div>''', ident="lasermind") + fascia(
    '''<h2>Il ciclo di una mossa</h2><p>Il sistema percepisce, ragiona e agisce. Questo principio è alla base della Embodied AI, cioè di un’intelligenza artificiale dotata di un corpo.</p>
<ol class="passi"><li><strong>Percezione</strong>La webcam riprende il tabellone e il modello restituisce colore e coordinate di ogni piolo.</li><li><strong>Calcolo</strong>Il programma confronta la riga con il codice e assegna i pioli neri e bianchi.</li><li><strong>Ragionamento</strong>A ogni turno Gemini riceve un prompt nuovo, con tutta la storia della partita, e propone la mossa.</li><li><strong>Azione</strong>Due servomotori puntano il laser sulla cella corretta. Una calibrazione su quattro punti corregge la prospettiva.</li></ol>
<div style="height:36px"></div><div class="griglia due"><figure><img src="/assets/img/lasermind-lettura.webp" alt="Pannello: colori rilevati verde, rosso, blu, rosso; quattro pioli neri; codice indovinato" loading="lazy" style="max-width:420px"><figcaption>Il pannello mostra i colori letti e il punteggio calcolato.</figcaption></figure>
<figure><img src="/assets/img/lasermind-vittoria.webp" alt="Schermata Hai vinto: codice segreto indovinato al quarto turno" loading="lazy" style="max-width:520px"><figcaption>La schermata mostra una partita vinta dalla persona al quarto turno.</figcaption></figure></div>''', ident="partita", chiara=True) + fascia(
    '<h2>Quattro modalità di gioco</h2><p>Due modalità richiedono soltanto il computer, mentre le altre due richiedono il tabellone reale.</p>' + griglia(
        scheda("L’IA indovina, a schermo", "La persona sceglie il codice e osserva come il modello riduce le possibilità."),
        scheda("L’IA indovina, con il robot", "Il laser indica la posizione in cui collocare i pioli sul tabellone."),
        scheda("La persona indovina, a schermo", "L’IA sceglie il codice e assegna il punteggio."),
        scheda("La persona indovina, con la webcam", "La persona gioca con i pioli reali; il sistema li rileva e risponde."))
    + '<div class="nota"><p>In alternativa a Gemini, la persona può sfidare il “Signor Knuth”, un algoritmo che trova sempre il codice in cinque mosse al massimo. Il confronto tra i due avversari evidenzia la differenza tra un modello che opera sul linguaggio e una procedura esatta.</p></div>') + fascia(
    '<h2>Che cosa si impara</h2><p>LaserMind è destinato ai laboratori della scuola secondaria, alle mostre e alle attività con maker e FabLab.</p>' + griglia(
        scheda("Logica e deduzione", "Gli studenti imparano a ridurre uno spazio di possibilità a partire da informazioni parziali."),
        scheda("Funzionamento di un modello", "Il pannello “Pensiero AI” mostra il prompt inviato e i passaggi del ragionamento."),
        scheda("Visione artificiale", "Gli studenti scoprono che cosa significa “vedere” per una macchina e in quali casi il sistema sbaglia."),
        scheda("Robotica", "Arduino, i servomotori e la calibrazione traducono il calcolo in movimento.")), ident="classe", chiara=True) + chiusura(
    "Una presentazione di LaserMind", "Il progetto può essere presentato dal vivo in una scuola, a una fiera o in un laboratorio.", "/contatti/", "Richiedi una presentazione")

# ------------------------------------------------------------------ chi sono
CHI = apertura("👋", "Chi sono", "Sono Edoardo Salza, ingegnere elettronico e laureato in Lettere, e insegno da oltre vent’anni. Il mio lavoro sull’intelligenza artificiale nasce dall’incontro tra queste due formazioni.",
    [("#percorso", "Il percorso"), ("#ricerca", "La ricerca"), ("#competenze", "Le competenze"), ("#perche", "Perché DidaBot")]) + fascia(
    '<h2>Il percorso</h2><p>La formazione tecnica mi permette di realizzare gli ambienti digitali. Gli studi di linguistica computazionale mi aiutano a comprendere come una macchina elabora il linguaggio e come si conduce un dialogo.</p>' + griglia(
        '<article class="scheda"><h3>Formazione</h3><ul><li><strong>Ingegneria elettronica</strong>, Politecnico di Torino, con una tesi su un codificatore vocale ibrido</li><li><strong>Lettere</strong>, 110 e lode, Università del Piemonte Orientale, con una tesi sull’estrazione di ontologie mediante automi a stati finiti</li><li>Diploma di perito in Elettronica e Telecomunicazioni</li></ul></article>',
        '<article class="scheda"><h3>Insegnamento</h3><ul><li>Dal 2002 negli istituti tecnici e professionali, anche nei corsi serali</li><li>Docente di ruolo dal 2011</li><li>Insegnamenti attuali: Sistemi Automatici, Robotica ed Elettronica</li><li>Assistenza didattica e consulenza per i laboratori di linguistica computazionale all’Università del Piemonte Orientale</li></ul></article>',
        '<article class="scheda"><h3>Incarichi</h3><ul><li>Tutor d’aula nei corsi PNRR su machine learning, visione artificiale e chatbot didattici</li><li>Docente formatore nei Summer Camp di Robotica</li><li>Tutor dei docenti neoassunti e nei percorsi di formazione scuola-lavoro</li></ul></article>'), ident="percorso") + fascia(
    '''<h2>La ricerca</h2><p>Fra il 2012 e il 2017 ho svolto attività di ricerca sull’elaborazione del linguaggio naturale e sulla rappresentazione della conoscenza. I miei lavori riguardano l’annotazione semantica di testi italiani, le ontologie e la semantica cognitiva del movimento.</p>
<ul class="carte"><li><b>2017</b><span><strong>Una proposta di applicazione della semantica cognitiva di Talmy alla didattica dell’italiano nella scuola del primo ciclo con metodo Montessori</strong>Relazione al convegno “Grammatica italiana fra teoria e didattica”, Università di Breslavia</span></li>
<li><b>2015</b><span><strong lang="en">A Cognitive Semantic based Ontology Representing Path Expression Formulas over a Linguistic Metamodel</strong>In “New Horizons in the Study of Motion”, cap. 8, Cambridge Scholars Publishing</span></li>
<li><b>2014</b><span><strong lang="en">Using NooJ for semantic annotation of Italian language corpora in the domain motion: a cognitive grounded approach</strong>Atti di FSMNLP, St Andrews, pp. 72-80, Association for Computational Linguistics</span></li>
<li><b>2014</b><span><strong lang="en">Using NooJ as a System for (Shallow) Ontology Population from Italian Texts</strong>In “Formalising Natural Language with NooJ 2013”, pp. 185-196, Cambridge Scholars Publishing</span></li></ul>''', ident="ricerca", chiara=True) + fascia(
    '<h2>Le competenze</h2>' + griglia(
        scheda("IA e modelli linguistici", "Sviluppo applicazioni con Gemini e Vertex AI, progetto prompt di sistema e realizzo chatbot dedicati alla didattica."),
        scheda("Didattica digitale", "Utilizzo C, C#, Python, Processing, MATLAB, Scilab e Arduino, insieme a simulatori come Tinkercad, Multisim e LabVIEW. Per la didattica mi avvalgo di Google Workspace for Education."),
        scheda("Web e cloud", "Pubblico applicazioni su Google Cloud e su server Linux. Conosco SQL, JSON, XML e le tecnologie semantiche RDF e OWL.")), ident="competenze") + fascia(
    '<h2>Le ragioni di DidaBot</h2>' + griglia(
        scheda("Partire dalla classe", "Gli studenti usano già l’IA, spesso come risolutore di esercizi. Il problema non è l’uso in sé, ma il modo in cui avviene."),
        scheda("Cambiare il rapporto", "L’IA può passare da strumento a cui delegare il lavoro a partner con cui ragionare."),
        scheda("Unire tecnica e linguaggio", "La tecnica permette di costruire l’ambiente, mentre la linguistica aiuta a guidare il dialogo.")), ident="perche", chiara=True) + chiusura(
    "Collaborazioni", "Sono disponibile per collaborazioni, interventi di formazione e progetti con scuole, case editrici ed enti.", "/contatti/", "Vai ai contatti")

# ------------------------------------------------------------------ contatti, ebook, privacy
CONTATTI = apertura("✉️", "Contatti", f'Per informazioni, dimostrazioni e collaborazioni è possibile scrivere a <a href="mailto:{EMAIL}">{EMAIL}</a>.') + fascia(
    '<h2>Ambiti di collaborazione</h2><p>Una breve descrizione dell’esigenza è sufficiente per avviare il contatto.</p>' + griglia(
        scheda("Docenti", "I docenti possono provare uno dei quattro chatbot. L’accesso viene attivato su richiesta, per un periodo concordato.", altro=prova(classe="")),
        scheda("Scuole", "Le scuole possono richiedere una dimostrazione, un chatbot configurato sulla programmazione del docente o una prima sperimentazione in classe, con la documentazione per il Dirigente e il DPO.", altro=posta("DidaBot per la scuola", "Scrivi per una scuola")),
        scheda("Enti di formazione", "I corsi per docenti trattano il funzionamento dell’IA, la progettazione di chatbot, la scrittura dei prompt, la protezione dei dati e la valutazione.", altro=posta("Formazione docenti", "Proponi un corso")),
        scheda("Case editrici", "Un chatbot costruito sui contenuti di un testo scolastico può seguire lo studente capitolo per capitolo. La collaborazione può riguardare anche pubblicazioni sull’IA nella didattica.", altro=posta("Collaborazione editoriale", "Proponi una collaborazione")),
        scheda("Accesso ai materiali", "L’accesso può riguardare le applicazioni contrassegnate dall’etichetta “Su richiesta”, i repository privati e i documenti per l’Istituto.", altro=posta("Richiesta di accesso", "Richiedi l’accesso")))
    + '<div class="nota"><p>I messaggi non devono contenere dati personali di studenti.</p></div>')

EBOOK = apertura("📘", "Creare chatbot educativi con Google Gemini", "L’ebook si rivolge ai docenti che desiderano progettare il proprio tutor, dal metodo didattico alla realizzazione.") + fascia(
    '''<h2>L’indice</h2><ol class="passi" style="margin-top:28px"><li><strong>Chatbot educativi</strong>Il capitolo presenta la teoria, l’architettura e i casi d’uso.</li><li><strong>Progettare il tutor</strong>Il capitolo conduce dal metodo didattico alla scrittura del prompt.</li><li><strong>Il tutor in aula</strong>Il capitolo affronta le norme, i prompt e l’uso didattico.</li></ol>
<div class="azioni"><span class="stato corso">In preparazione</span></div><div class="nota"><p>L’ebook non è ancora pubblicato. Chi desidera ricevere un avviso alla pubblicazione può scrivere a ''' + posta("Ebook chatbot educativi", EMAIL) + ".</p></div>") + chiusura(
    "La struttura di un prompt", "La pagina di DidaBot illustra i blocchi che compongono le istruzioni di un tutor.", "/didabot/#prompt", "Vedi la struttura")

PRIVACY = apertura("🔒", "Privacy di questo sito", "Questa pagina riguarda il sito di presentazione. I chatbot dispongono di una propria informativa, che viene mostrata prima dell’accesso.") + fascia(f'''
<h2>In breve</h2><p>Il sito è composto da pagine statiche. Il sito non usa cookie, non contiene moduli da compilare né strumenti di statistica o di pubblicità e non carica caratteri o immagini da altri siti.</p>
<h3 class="gruppo">Titolare del trattamento</h3><p>Il titolare del trattamento è Edoardo Salza, contattabile all’indirizzo {EMAIL}.</p>
<h3 class="gruppo">Ospitalità delle pagine</h3><p>Le pagine sono pubblicate con GitHub Pages. Per renderle disponibili e proteggerle, GitHub riceve e può registrare l’indirizzo IP di chi le visita, secondo la <a href="https://docs.github.com/it/site-policy/privacy-policies/github-general-privacy-statement">propria informativa</a>. I dati possono essere trattati anche fuori dall’Unione europea.</p>
<h3 class="gruppo">Messaggi di posta elettronica</h3><p>L’indirizzo e il contenuto dei messaggi ricevuti servono soltanto per rispondere e sono conservati per il tempo necessario allo scambio. La casella è fornita da Google.</p>
<h3 class="gruppo">Collegamenti esterni</h3><p>Alcune applicazioni si aprono su claude.ai e alcuni repository su GitHub. In questi casi si applicano le condizioni dei rispettivi servizi.</p>
<h3 class="gruppo">Diritti dell’interessato</h3><p>L’interessato può chiedere l’accesso ai propri dati, la loro rettifica o la loro cancellazione scrivendo all’indirizzo indicato sopra. L’interessato può inoltre proporre reclamo al Garante per la protezione dei dati personali.</p>
<h3 class="gruppo">Dati trattati dai chatbot</h3><p>I dati trattati da DidaBot sono descritti nella pagina <a href="/didabot/scuole/#dati">DidaBot per le scuole</a>.</p>''')

PAGINE = [
    dict(via="/", sezione="", titolo="IA e Didattica · Edoardo Salza", descrizione="Chatbot didattici maieutici, applicazioni interattive e percorsi per comprendere l’intelligenza artificiale e insegnarla a scuola.", corpo=HOME),
    dict(via="/didattica-con-ia/", sezione="con-ia", titolo="Didattica con l’IA", descrizione="Materiali interattivi per docenti e studenti, dalla scuola primaria alla secondaria.", corpo=CON_IA),
    dict(via="/applicazioni/", sezione="applicazioni", titolo="Applicazioni", descrizione="Simulatori di logica, esercizi guidati, materiali Montessori e giochi da aprire nel browser.", corpo=APPLICAZIONI),
    dict(via="/didattica-dell-ia/", sezione="dell-ia", titolo="Didattica dell’IA", descrizione="Corsi e presentazioni per comprendere il funzionamento dell’intelligenza artificiale e insegnarla.", corpo=DELL_IA),
    dict(via="/didabot/", sezione="didabot", titolo="DidaBot", descrizione="Chatbot maieutici per la scuola, DidaBot Studio e il modello per crearne di nuovi.", corpo=DIDABOT),
    dict(via="/didabot/scuole/", sezione="didabot", titolo="DidaBot per le scuole", descrizione="Passi, dati trattati, norme e documenti per un Istituto che valuta DidaBot.", corpo=SCUOLE),
    *[dict(via=f"/didabot/{BOT_VIA[b[2]]}/", sezione="didabot", titolo=f"DidaBot {b[1]}", descrizione=f"{b[1]}: argomenti, conversazioni registrate e richiesta di prova.", corpo=pagina_bot(*b)) for b in BOT],
    dict(via="/progetto/", sezione="didabot", titolo="Il metodo di DidaBot", descrizione="Maieutica, scomposizione, feedback guidato e aderenza al programma.", corpo=METODO),
    dict(via="/progetti/", sezione="progetti", titolo="Progetti", descrizione="LaserMind: Gemini, visione artificiale e un robot laser per un gioco di deduzione.", corpo=PROGETTI),
    dict(via="/chi-sono/", sezione="", titolo="Chi sono", descrizione="Edoardo Salza, ingegnere elettronico, laureato in Lettere e docente.", corpo=CHI),
    dict(via="/contatti/", sezione="", titolo="Contatti", descrizione="Recapiti per dimostrazioni, corsi e collaborazioni.", corpo=CONTATTI),
    dict(via="/ebook/", sezione="con-ia", titolo="Creare chatbot educativi con Google Gemini", descrizione="Un ebook per docenti, in preparazione.", corpo=EBOOK),
    dict(via="/privacy/", sezione="", titolo="Privacy", descrizione="Come il sito tratta i dati di chi lo visita.", corpo=PRIVACY),
]

# indirizzi del vecchio sito
RINVII = {"/home/": "/", "/bot/": "/didabot/", "/risorse/": "/didattica-con-ia/", "/privacy-sicurezza/": "/didabot/scuole/", "/privacy.html": "/privacy/",
          "/collaborazioni/": "/contatti/", "/laboratori/": "/applicazioni/", "/ardututor/": "/didabot/"}
