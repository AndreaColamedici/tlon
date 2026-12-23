#!/usr/bin/env python3
"""Controlla che ogni pagina HTML si legga anche senza JavaScript.

Uso: pip install html5lib ; python3 tools/controlla-leggibilita.py
Esce con codice 1 se una pagina perde più di metà del testo: di solito è
uno <style> non chiuso dentro <noscript>, che inghiotte il resto della pagina.
"""
import pathlib, sys
import html5lib

def testo(sorgente, scripting):
    parser = html5lib.HTMLParser(tree=html5lib.getTreeBuilder("etree"), namespaceHTMLElements=False)
    def visita(nodo):
        fuori = "" if nodo.tag in ("script", "style", "noscript") else (nodo.text or "")
        for figlio in nodo:
            if isinstance(figlio.tag, str):
                fuori += visita(figlio)
            fuori += " " + (figlio.tail or "")
        return fuori
    corpo = parser.parse(sorgente, scripting=scripting).find("body")
    return " ".join(visita(corpo).split()) if corpo is not None else ""

radice = pathlib.Path(__file__).resolve().parent.parent
rotte = []
for pagina in sorted(radice.rglob("*.html")):
    s = pagina.read_text(encoding="utf-8")
    con, senza = len(testo(s, True)), len(testo(s, False))
    if con > 100 and senza < con / 2:
        rotte.append(f"{pagina.relative_to(radice)}: {senza} caratteri su {con}")
print("\n".join(rotte) or "Tutte le pagine si leggono senza JavaScript.")
sys.exit(1 if rotte else 0)
