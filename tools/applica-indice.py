#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mette in edizioni.html l'indice analitico del catalogo (assets/data/parole.json).

Le parole sono link veri allo shop: senza JavaScript la pagina funziona lo stesso.
Rilanciare dopo tools/genera-parole.py. Idempotente: riscrive ciò che sta fra i marcatori.
"""
import html, io, json, os, re

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOP = 'https://shop.tlon.it/prodotto/%s/?utm_source=tlon.it&amp;utm_medium=indice&amp;utm_campaign=%s'
APRE = 'anvedi'


def main():
    d = json.load(io.open(os.path.join(SITE, 'assets/data/parole.json'), encoding='utf-8'))
    li = ''.join('<li%s><a id="parola-%s" href="%s" data-l="%s">%s</a></li>\n'
                 % ('' if p['w'] >= 5 or p['s'] == APRE else ' class="oltre"', p['s'],
                    SHOP % (d['libri'][p['l'][0]]['s'], p['s']), ','.join(map(str, p['l'])), html.escape(p['n']))
                 for p in d['parole'])
    sezione = """<!-- INDICE: generato da tools/applica-indice.py -->
<section class="indice" id="indice">
<div class="indice-testa">
<h1>Edizioni Tlon</h1>
<p>Il catalogo come un libro solo, e questo è il suo indice analitico. Scegli una parola: si apre il libro che ci lavora.</p>
<div class="indice-cerca"><label for="cercaParola">Cerca una parola, un titolo, un nome</label><input id="cercaParola" type="search" autocomplete="off" spellcheck="false"></div>
</div>
<div class="indice-corpo">
<div><ul class="parole" id="parole">
%s</ul>
<p class="indice-vuoto" id="paroleVuoto" hidden>Nessuna parola così nell’indice. <a href="https://shop.tlon.it/catalogo/casa-editrice/">Guarda tutto il catalogo</a></p>
<button class="indice-tutte" id="paroleTutte" type="button" hidden>Mostra tutte le parole</button></div>
<aside class="scheda-libro" id="schedaLibro" aria-live="polite" hidden></aside>
</div>
</section>
<!-- /INDICE -->""" % li
    path = os.path.join(SITE, 'edizioni.html')
    s = io.open(path, encoding='utf-8').read()
    s = re.sub(r'<!-- INDICE: .*?<!-- /INDICE -->', lambda m: sezione, s, flags=re.S)
    io.open(path, 'w', encoding='utf-8').write(s)
    print(len(d['parole']), 'parole nell’indice')


if __name__ == '__main__':
    main()
