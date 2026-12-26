#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L'indice analitico del catalogo: assets/data/parole.json.

Fonti: la lettura dei saggi (~/catalogo-tlon/mappa/lettura/schede-tutte.json) e i prodotti
pubblici dello shop (Store API, categoria Edizioni Tlon). Le definizioni delle schede sono
scritte dai lettori e NON vengono pubblicate: di ogni libro si riporta un passo alla lettera.
Lo leggono edizioni.html (tools/applica-indice.py) e le schede dello shop (tools/shop/).

Uso:  python3 tools/genera-parole.py
"""
import html, io, json, os, re, unicodedata, urllib.request

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEDE = os.path.expanduser('~/catalogo-tlon/mappa/lettura/schede-tutte.json')
API = 'https://shop.tlon.it/wp-json/wc/store/v1/products?category=19&per_page=100&page=%d'


# parole troppo generiche fuori dal loro libro, per dire qualcosa in un indice
GENERICHE = set('''figure nodo protocollo zona gioia genio fuga rottura resistenze riflessione ricostruzione opera
narrazione reset step-by-step woop svoltare talento condizionamento contingenza identificazione dispositivo soglia
posizionamento secondo-piano il-terzo robot propedeutica triangolo-punto-quadrato prevenzione-in-situazione
piano-sostenibile concentrazione-e-ripetizione esercizio-del-te normativita un-padre senza-legge'''.split())
FRANCESE = re.compile(r'\b(?:les|nous|elles?|dans|avec|sont|pour)\b', re.I)


def piano(s):
    s = unicodedata.normalize('NFKD', html.unescape(s).lower())
    return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in s if not unicodedata.combining(c))).strip()


def prodotti():
    out, p = [], 1
    while True:
        r = urllib.request.urlopen(urllib.request.Request(API % p, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60)
        out += json.load(r)
        if p >= int(r.headers.get('x-wp-totalpages', 1)):
            return out
        p += 1


def voci():
    """slug del prodotto → voce dell'Enciclopedia di Tlon."""
    out, base = {}, os.path.join(SITE, 'enciclopedia', 'voce')
    for v in sorted(os.listdir(base)):
        s = io.open(os.path.join(base, v, 'index.html'), encoding='utf-8').read()
        for u in set(re.findall(r'https://shop\.tlon\.it/prodotto/([^/"?]+)', s)):
            out.setdefault(u, []).append([v, html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1))).strip()])
    return out


def main():
    pp = [(p, piano(p['name'])) for p in prodotti()]
    enc, libri, parole, fuori = voci(), [], {}, []
    for x in json.load(io.open(SCHEDE, encoding='utf-8')):
        t = piano(x['titolo'])
        cand = [q for q in pp if q[1].startswith(t) or (len(t) > 12 and t in q[1])]
        if not cand:
            t2 = piano(x['titolo'].split('.')[0])
            cand = [q for q in pp if len(t2) > 9 and q[1].startswith(t2)]
        if not cand:
            fuori.append(x['titolo'])
            continue
        p = min(cand, key=lambda q: len(q[1]))[0]
        nome = re.sub(r'\s*\[[^\]]*\]', '', html.unescape(p['name']))
        titolo, _, autore = nome.rpartition(' – ')
        if any(l['s'] == p['slug'] for l in libri):
            continue
        nomi = [c['nome'].strip() for c in x['concetti']]
        passi = [q['testo'].strip() for q in x['passi'] if 40 < len(q['testo']) < 330
                 and len(FRANCESE.findall(q['testo'])) < 2]
        passi.sort(key=lambda q: (-sum(piano(n) in piano(q) for n in nomi), len(q)))
        i = len(libri)
        libri.append({'s': p['slug'], 't': titolo or nome, 'a': autore, 'i': p['images'][0]['thumbnail'] if p['images'] else '',
                      'p': passi[0] if passi else '', 'c': x['campo'], 'v': enc.get(p['slug'], [])})
        for n in nomi:
            n = re.sub(r'\s*\([^)]*\)', '', n)
            n = re.sub(r'[«»"]', '', n).strip().replace("'", '’')
            if len(n) <= 34 and '/' not in n and (x.get('peso') or 0) > 1 and piano(n).replace(' ', '-') not in GENERICHE:
                parole.setdefault(piano(n).replace(' ', '-'), {'n': n[0].upper() + n[1:], 'l': [], 'w': 0})
                k = parole[piano(n).replace(' ', '-')]
                k['l'].append(i)
                k['w'] = max(k['w'], x.get('peso') or 0)
    out = {'libri': libri, 'parole': [dict(s=k, **v) for k, v in sorted(parole.items())]}
    for dove in ('assets/data', 'tools/shop/tlon-casa'):
        io.open(os.path.join(SITE, dove, 'parole.json'), 'w', encoding='utf-8').write(
            json.dumps(out, ensure_ascii=False, separators=(',', ':')))
    print(len(libri), 'libri,', len(parole), 'parole; senza scheda nello shop:', '; '.join(fuori))


if __name__ == '__main__':
    main()
