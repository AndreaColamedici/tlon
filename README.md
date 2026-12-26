# Tlon.it

Sito web di Tlon – Scuola di Filosofia e Immaginazione.

## Struttura

```
/
├── index.html                      → tlon.it/
├── CNAME                           → configurazione dominio
├── maura-gancitano/
│   └── index.html                  → tlon.it/maura-gancitano/
├── andrea-colamedici/
│   └── index.html                  → tlon.it/andrea-colamedici/
└── assets/
    └── images/
        └── maura-gancitano.jpg
```

## Calendario

`assets/data/eventi.json` è la fonte; `tools/genera-news.py` produce news.html e `tools/genera-home-news.py` rigenera i blocchi del calendario nelle tre home (sei prossimi, otto passati, contatore) dallo stesso JSON; le voci con `"home": true` hanno la precedenza.

## Immagini della home

`tools/applica-immagini-home.py` inserisce (una volta sola) le immagini e le icone nelle sezioni della home che erano solo testo: la mappa incisa del pianeta, la foto del Teatro Municipale nella sezione News (la cella «in programma» ospita invece «Il prossimo appuntamento» e la linea del tempo dei mesi a venire, composti dal DOM da `tools/prossimo_news.py` e applicati con `tools/applica-prossimo-news.py`), la natura morta della Tlonletter, le dieci icone a tratto di `tools/icone_dimensioni.py`, le fotografie delle quattro librerie. Le immagini stanno in `assets/images/home/`; la mappa e la natura morta sono state generate il 19 ottobre 2026 e vanno rigenerate solo se si cambia soggetto.

Il tema «Laboratorio sul presente» (2 novembre 2026) sta nelle tre home e in `assets/css/home.css`, che si modificano direttamente; i token e le regole sono in `tools/MASTER.md`. I font (Bricolage Grotesque variabile, IBM Plex Sans variabile, IBM Plex Mono) sono in `assets/fonts/`. La home non carica più `tlonletter.css` ed `evidenza.css`, che restano per le altre pagine.

Il pianeta e l'indice delle dimensioni sono un oggetto solo (`assets/js/pianeta.js`, stile in `assets/css/home.css`): globo WebGL con la geografia di sempre (seme 1940, soglia 0.49), una terra per ogni nome, in ordine di longitudine; i nomi si cambiano nell'HTML delle tre home, sezione `#dimensioni`. La carta affiancata è stata tolta il 26 dicembre 2026.

`tools/applica-fabbrica.py` mette «La fabbrica della bellezza» (Rizzoli, 3 novembre 2026) in evidenza nelle tre home (Botanica scende fra i nuovi libri), apre nella pagina di Maura (IT e en.html) una sezione nel blu del minisito con il dipinto, il libro e le sei tappe, e aggiunge la scheda nelle versioni en/, es/, zh/. Idempotente; le tappe sono nella lista TAPPE dello script e vanno tenute allineate a `genera-fabbricabellezza.py`.

## Il guscio comune e lo shop

`tools/tema_interno.py` porta le pagine interne nel sistema di `tools/MASTER.md`: token, testata con il passaggio allo shop, piede. Le parti comuni stanno in `assets/css/casa.css`; `genera_comune.py` lo applica da sé a news e press. Il colore e la fotografia delle testate interne stanno nel dizionario `CAMPI`. `tools/genera-racconto.py` riscrive il corpo di Il Progetto e di Eventi, in italiano e in inglese: testi, luoghi e fotografie stanno nelle liste in testa allo script, stile e movimento in `assets/css/racconto.css` e `assets/js/racconto.js`, le foto in `assets/images/racconto/`. A ogni evento importante si aggiorna la lista della vetrina e si rilancia. `tools/genera-ritratti.py` scrive le pagine di Andrea e di Maura (IT, EN): libri, traduzioni e palchi nelle liste in testa allo script, biografie, podcast e curriculum in `tools/ritratti.json`; a ogni libro o traduzione nuova si aggiorna la lista e si rilancia. `tools/genera-librerie.py` scrive la pagina Librerie (IT, EN): indirizzi, orari e fotografie nelle liste in testa allo script. `tools/genera-formazione.py` scrive Formazione (IT, EN): formati, temi, aziende e atenei nelle liste; le sedie sono in `assets/js/aula.js`. `tools/genera-podcast.py` scrive Podcast e Il Pod (IT, EN): ospiti con la loro puntata, progetti, vincitori ed edizioni nelle liste, da aggiornare a ogni edizione del premio; l'onda della voce è in `assets/js/onda.js`, il cavo in `assets/js/pod.js`.

`tools/genera-mondo.py` scrive l'apertura delle tre home, il pianeta di fotografie e copertine: foto, librerie e libri nelle liste in testa allo script, che compone il foglio `assets/images/home/mondo-*.webp` e `assets/data/mondo.json`. Il movimento è in `assets/js/mondo.js` (WebGL, senza librerie); `mondo.webp` è l'immagine ferma per chi non ha JavaScript o WebGL.

`tools/genera-catalogo-home.py` va rilanciato a ogni uscita: riscrive nelle tre home lo scaffale con i libri di Andrea e Maura (elenco `NOSTRI`, scelto a mano, dentro lo script) e il muro con tutti i libri della casa editrice disponibili nello shop. Lo stile è in `assets/css/home.css`, il comportamento in `assets/js/home.js`.

`tools/genera-parole.py` ricava l'indice analitico del catalogo (`assets/data/parole.json`) dalla lettura dei saggi in `~/catalogo-tlon` e dai prodotti dello shop; `tools/applica-indice.py` lo scrive in `edizioni.html`. Le definizioni delle schede non si pubblicano: di ogni libro si riporta un passo alla lettera.

`tools/shop/tlon-casa/` è il plugin WordPress che dà allo shop la stessa identità: stile, pulsante «Vai su Tlon.it» nella testata, «Le parole di questo libro» in ogni scheda, l'indice prima del piede. Si installa come zip e si disattiva con un clic.
