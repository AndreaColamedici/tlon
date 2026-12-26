#!/usr/bin/env python3
"""I libri in home: prima quelli di Andrea e Maura (apertura e scaffale), poi il muro della casa editrice.

NOSTRI è un elenco scelto a mano: l'ordine è quello in pagina, i primi con un colore stanno in apertura.
Il muro viene invece dalla Store API di shop.tlon.it (categoria Edizioni Tlon). Riscrive nelle tre home i blocchi
tra i marcatori libro, info, nostri e muro. Da rilanciare a ogni uscita:
    python3 tools/genera-catalogo-home.py
Serve ImageMagick (magick). Nessun prezzo in pagina: resta nello shop.
"""
import colorsys, html, json, pathlib, re, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor

RADICE = pathlib.Path(__file__).resolve().parent.parent
MURO, SCAFFALE = RADICE / 'assets/images/muro', RADICE / 'assets/images/nostri'
DATI = RADICE / 'assets/data/muro.json'
NEGOZIO = 'https://shop.tlon.it/wp-json/wc/store/v1/products'
API = NEGOZIO + '?category=19&per_page=100&orderby=date&page=%d'
AM, MA, A, M = 'Andrea Colamedici, Maura Gancitano', 'Maura Gancitano, Andrea Colamedici', 'Andrea Colamedici', 'Maura Gancitano'
XA = 'Jianwei Xun / Andrea Colamedici'
# id nello shop, titolo, autori, copertina (file della casa, oppure ritaglio LxA+X+Y dell'immagine dello shop, 'bordo' = togli il fondo,
# None = immagine intera), editore e anno (nello scaffale si vede solo l'editore); per l'apertura: colore del campo, pagina dedicata
NOSTRI = [
    (108809, 'La fabbrica della bellezza', M, ('fabbricabellezza/img/copertina-1500.webp', '1290x1921+210+0'), 'Rizzoli, 2026', '#2B4A8C', './fabbricabellezza/'),
    (107715, 'Animali narrativi', M, ('assets/libri/animali-narrativi.jpg', None), 'Marsilio, 2026', '#C3DAD6', None),
    (107578, 'Arcipelago delle realtà', A, ('assets/libri/arcipelago.jpg', None), 'UTET, 2026', '#2C6C98', None),
    # fuori dallo shop: al posto dell'id un nome, e la pagina dedicata fa da link. Copertina trovata solo piccola: resta nello scaffale
    ('prompt-thinking', 'Prompt Thinking', XA, ('assets/libri/prompt-thinking.jpg', None), 'Polity Press, 2026', None, 'https://andreacolamedici.com/prompt-thinking.html'),
    (106419, 'Botanica della meraviglia', AM, ('assets/libri/botanica.jpg', None), 'HarperCollins, 2025', '#24472F', None),
    (105093, 'Ipnocrazia', XA, ('assets/images/ipnocrazia-it.jpg', None), 'Tlon, 2025', '#17171F', './ipnocrazia.html'),
    (104642, 'L’algoritmo di Babele', 'Andrea Colamedici, Simone Arcagni', None, 'Solferino, 2024', '#B8322A', None),
    (103839, 'Erotica dei sentimenti', M, '412x680+240+81', 'Einaudi, 2024'),
    (103539, 'Perché studiare filosofia (non) è noioso', M, 'bordo', 'Mondadori, 2024'),
    (106768, 'Ma chi me lo fa fare?', AM, 'bordo', 'HarperCollins, 2023'),
    (96360, 'Specchio delle mie brame', M, '408x614+241+143', 'Einaudi, 2022'),
    (91733, 'L’alba dei nuovi dèi', AM, 'bordo', 'Mondadori, 2021'),
    (103702, 'Prendila con filosofia', AM, 'bordo', 'HarperCollins, 2021'),
    (103704, 'Liberati della brava bambina', MA, 'bordo', 'HarperCollins, 2019'),
    (8726, 'La società della performance', MA, '430x610+236+159', 'Tlon, 2018'),
    (58083, 'Il codice del mito', A, '406x614+243+144', 'Mursia'),
    (5031, 'Lezioni di meraviglia', AM, '430x608+236+159', 'Tlon, 2017'),
    (1309, 'Tu non sei Dio', AM, '419x596+230+146', 'Tlon, 2016'),
    (1219, 'Madda sulla luna', A, '632x539+136+189', 'Tlon, 2016'),
]
TESTI = {
    'index.html': dict(compra='Vai al libro nello shop', altro='Un altro libro', titolo='Tutti i libri della casa editrice', nostri='I libri di Andrea e Maura', pagina='La pagina del libro', avanti='Avanti', indietro='Indietro',
        colore='Per colore', data='Dal più recente', parola='Per parola', indice='./edizioni.html', shop='Entra nello shop',
        ordine='Ordina le copertine'),
    'index-en.html': dict(compra='See the book in the shop', altro='Another book', titolo='All the books from our publishing house', nostri='Books by Andrea and Maura', pagina='About the book', avanti='Next', indietro='Back',
        colore='By colour', data='Newest first', parola='', indice='', shop='Enter the shop', ordine='Sort the covers'),
    'index-es.html': dict(compra='Ver el libro en la tienda', altro='Otro libro', titolo='Todos los libros de la editorial', nostri='Los libros de Andrea y Maura', pagina='La página del libro', avanti='Siguiente', indietro='Atrás',
        colore='Por color', data='Más recientes', parola='', indice='', shop='Entra en la tienda', ordine='Ordenar las cubiertas'),
}


def leggi(url):
    r = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(r, timeout=40).read()


def catalogo():
    libri, pagina = [], 1
    while True:
        lotto = json.loads(leggi(API % pagina))
        libri += lotto
        if len(lotto) < 100:
            break
        pagina += 1
    esito = []
    for p in libri:
        if not p['is_in_stock'] or not p['images'] or 'sospeso' in p['slug']:
            continue
        nome = html.unescape(p['name']).replace("'", '’')
        titolo, _, autore = nome.rpartition(' – ')
        esito.append(dict(id=p['id'], t=titolo or autore, a=autore if titolo else '', u=p['permalink'],
                          mini=p['images'][0].get('thumbnail') or p['images'][0]['src']))
    return esito


def webp(url, dove, lato, q):
    if dove.exists():
        return
    subprocess.run(['magick', '-', '-resize', f'{lato}x{lato}^', '-gravity', 'center', '-extent', f'{lato}x{lato}',
                    '-strip', '-quality', str(q), str(dove)], input=leggi(url), check=True)


def nostro(v):
    """Una riga di NOSTRI con copertina ritagliata, larghezza e link; None se lo shop non lo vende più."""
    numero, titolo, autori, taglio, editore, campo, pagina = (*v, None, None, None)[:7]
    p = json.loads(leggi(f'{NEGOZIO}/{numero}')) if isinstance(numero, int) else dict(is_in_stock=True, permalink=pagina)
    if not p['is_in_stock']:
        return None
    f = SCAFFALE / f'{numero}.webp'
    if not f.exists():
        file, taglio = taglio if isinstance(taglio, tuple) else (None, taglio)
        opera = {None: [], 'bordo': ['-fuzz', '14%', '-trim']}.get(taglio) if taglio in (None, 'bordo') else ['-crop', taglio]
        subprocess.run(['magick', '-', *opera, '+repage', '-resize', 'x1400>', '-strip', '-quality', '80', str(f)],
                       input=(RADICE / file).read_bytes() if file else leggi(p['images'][0]['src']), check=True)
    w, h = map(int, subprocess.run(['magick', 'identify', '-format', '%w %h', str(f)], capture_output=True, text=True, check=True).stdout.split())
    return dict(i=numero, t=titolo, a=autori, e=editore, u=p['permalink'], c=campo, p=pagina, w=w, h=h)


def colore(file):
    """Il colore che pesa di più, contando la saturazione: (tinta, saturazione media, luce, esadecimale)."""
    grezzo = subprocess.run(['magick', str(file), '-sample', '100x100!', '-depth', '8', 'rgb:-'], capture_output=True, check=True).stdout
    punti = [tuple(grezzo[i:i + 3]) for i in range(0, len(grezzo), 3)]
    cesti, croma = {}, 0
    for r, g, b in punti:
        h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        c = (max(r, g, b) - min(r, g, b)) / 255
        croma += c
        if .22 < l < .9:
            cesti.setdefault((int(h * 18), int(l * 4)), []).append((c, r, g, b))
    pesa = lambda v: sum(x[0] ** 2.6 for x in v)
    v = max(cesti.values(), key=pesa) if cesti else [(0, 58, 63, 71)]
    v = sorted(v, reverse=True)[:max(4, len(v) // 5)]
    rgb = tuple(sum(x[k] for x in v) // len(v) for k in (1, 2, 3))
    h, l, _ = colorsys.rgb_to_hls(*(x / 255 for x in rgb))
    return h, croma / len(punti), l, '#%02X%02X%02X' % rgb


def testo_su(esa):
    """Inchiostro o bianco: quello che contrasta di più."""
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    lum = lambda e: sum(k * f(int(e[i:i + 2], 16) / 255) for k, i in ((.2126, 1), (.7152, 3), (.0722, 5)))
    L = lum(esa)
    return '#0E1116' if (L + .05) / (lum('#0E1116') + .05) >= 1.05 / (L + .05) else '#FFFFFF'


def blocco(s, nome, dentro):
    m = re.compile(r'(<!-- %s:inizio -->).*?(<!-- %s:fine -->)' % (nome, nome), re.S)
    assert len(m.findall(s)) == 1, nome
    return m.sub(lambda x: x[1] + '\n' + dentro + '\n' + x[2], s)


def utm(u, dove):
    return html.escape(u + ('&' if '?' in u else '?') + 'utm_source=tlon.it&utm_medium=home&utm_campaign=' + dove)


def main():
    MURO.mkdir(parents=True, exist_ok=True); SCAFFALE.mkdir(parents=True, exist_ok=True)
    libri = catalogo()
    with ThreadPoolExecutor(6) as p:
        list(p.map(lambda l: webp(l['mini'], MURO / f"{l['id']}.webp", 200, 62), libri))
        nostri = [l for l in p.map(nostro, NOSTRI) if l]
        tinte = list(p.map(lambda l: colore(MURO / f"{l['id']}.webp"), libri))
    for l, c in zip(libri, tinte):
        l['c'] = c
    # l'arcobaleno parte dai rossi; in fondo, dal chiaro allo scuro, le copertine senza colore
    vivi = [l for l in libri if l['c'][1] >= .13]
    spenti = [l for l in libri if l['c'][1] < .13]
    fila = sorted(vivi, key=lambda l: (int(((l['c'][0] + .04) % 1) * 18), -l['c'][2])) + sorted(spenti, key=lambda l: -l['c'][2])
    recenti = {l['id']: i for i, l in enumerate(libri)}
    for vecchio in [*MURO.glob('*.webp')]:
        if int(vecchio.stem) not in recenti:
            vecchio.unlink()
    apertura = [l for l in nostri if l['c']]
    DATI.write_text(json.dumps([dict(l, s=testo_su(l['c'])) for l in apertura], ensure_ascii=False, separators=(',', ':')) + '\n')
    n = len(fila)
    resto = lambda col: f'span {col - n % col}' if col - n % col >= 4 else '1 / -1'
    for file, t in TESTI.items():
        f = RADICE / file; s = f.read_text(); p = apertura[0]
        s = blocco(s, 'libro',
            f'''<a class="libro-foto" href="{utm(p['u'], 'apertura')}"><img src="./assets/images/nostri/{p['i']}.webp" alt="{html.escape(p['t'])}" width="{p['w']}" height="{p['h']}" fetchpriority="high"></a>''')
        s = blocco(s, 'info',
            f'''<div class="libro-info" aria-live="polite"><p class="libro-titolo">{html.escape(p['t'])}</p><p class="libro-autore">{html.escape(p['a'])}<b>{p['e']}</b></p>
<p class="libro-azioni"><a class="libro-compra" href="{utm(p['u'], 'apertura')}">{t['compra']}</a><a class="libro-pagina" href="{p['p'] or './'}"{'' if p['p'] else ' hidden'}>{t['pagina']}</a><button type="button" class="libro-altro" hidden>{t['altro']}</button></p></div>''')
        # il colore sta sulla radice: vale per apertura e pianeta anche senza script
        s = re.sub(r'<html lang="(\w+)"[^>]*>', lambda m: f'<html lang="{m[1]}" style="--campo:{p["c"]};--su-campo:{testo_su(p["c"])}">', s, count=1)
        volumi = '\n'.join(
            f'<li><a href="{utm(l["u"], "nostri") if isinstance(l["i"], int) else l["u"]}"><img src="./assets/images/nostri/{l["i"]}.webp" alt="" width="{l["w"]}" height="{l["h"]}" loading="lazy" decoding="async"><strong>{html.escape(l["t"])}</strong><span>{html.escape(l["a"])}</span><b>{html.escape(l["e"].split(",")[0])}</b></a></li>'
            for l in nostri)
        s = blocco(s, 'nostri',
            f'''<div class="nostri-testa"><h2 id="nostriTitolo">{t['nostri']}</h2><div class="nostri-passo"><button type="button" data-passo="-1" aria-label="{t['indietro']}">←</button><button type="button" data-passo="1" aria-label="{t['avanti']}">→</button></div></div>
<ul class="nostri-fila">
{volumi}
</ul>''')
        tessere = '\n'.join(
            f'<li style="--d:{recenti[l["id"]]}"><a href="{utm(l["u"], "muro")}" data-a="{html.escape(l["a"])}"><img src="./assets/images/muro/{l["id"]}.webp" alt="{html.escape(l["t"])}" width="200" height="200" loading="lazy" decoding="async"></a></li>'
            for l in fila)
        parola = f'<a href="{t["indice"]}">{t["parola"]}</a>' if t['parola'] else ''
        s = blocco(s, 'muro',
            f'''<div class="muro-testa"><h2 class="muro-titolo" id="muroTitolo"><span>{t['titolo']}</span></h2>
<div class="muro-ordine" role="group" aria-label="{t['ordine']}"><button type="button" data-ordine="colore" aria-pressed="true">{t['colore']}</button><button type="button" data-ordine="data" aria-pressed="false">{t['data']}</button>{parola}</div></div>
<ul class="muro-griglia" style="--resto16:{resto(16)};--resto11:{resto(11)}">
{tessere}
<li class="muro-shop"><a href="{utm('https://shop.tlon.it/', 'muro')}">{t['shop']}</a></li>
</ul>''')
        f.write_text(s)
    print(n, 'nel muro;', len(nostri), 'di Andrea e Maura;', len(apertura), 'in apertura')


if __name__ == '__main__':
    main()
