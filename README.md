# IA e Didattica

Sito di presentazione dei lavori di Edoardo Salza su intelligenza artificiale e didattica, pubblicato con GitHub Pages.

- `_sorgente/contenuti.py`: tutti i testi e i collegamenti.
- `_sorgente/genera.py`: crea le pagine. Dopo una modifica: `python3 _sorgente/genera.py`. Non servono librerie.
- `assets/`: aspetto (`sito.css`), animazioni (`sito.js`), immagini, caratteri e documenti.

Per attivare il collegamento di un lavoro oggi "Su richiesta" basta cambiare il suo stato da `RICHIESTA` ad `APERTA` in `contenuti.py`.
Le cartelle `home`, `bot`, `risorse`, `privacy-sicurezza`, `collaborazioni`, `laboratori` e `ardututor` rimandano dai vecchi indirizzi ai nuovi.

Il sito non carica nulla da altri siti e non usa cookie. I caratteri Bricolage Grotesque e Atkinson Hyperlegible Next hanno licenza SIL OFL 1.1 (testi in `assets/font/`).

© 2025-2026 Edoardo Salza. Testi e immagini: tutti i diritti riservati.

## Chat registrate e richiesta di prova

- Le conversazioni delle pagine `didabot/robotica`, `didabot/sistemi-automatici` e `didabot/matematica` sono registrazioni: il sito non chiama nessun modello.
- `_sorgente/chat/scelta.json` dice quali domande mostrare; `_sorgente/chat/importa.mjs` le legge dalle esportazioni dei chatbot (istruzioni in testa al file) e scrive `registrazioni.json`. Poi si rilancia `genera.py`.
- L'indirizzo del pulsante «Richiedi una prova» è `EMAIL_PROVE` in `_sorgente/contenuti.py`.
- I video si aggiungono nel dizionario `VIDEO` di `contenuti.py`. Il confronto con un chatbot generico sta in `_sorgente/confronto.py` e compare solo quando le prove sono complete.
