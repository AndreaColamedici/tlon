#!/usr/bin/env python3
"""L'apertura delle tre home: un pianeta fatto di fotografie e libri, che si compone e in cui si entra scorrendo.

Impagina le immagini in un foglio unico (4096 e 2048 px), scrive le tessere con posizione sulla sfera, didascalia e
link in assets/data/mondo.json e il blocco «apertura» nelle home. Movimento in assets/js/mondo.js, stile in home.css.
Per cambiare un pezzo del pianeta: una riga in FOTO o in LIBRI. Uso: python3 tools/genera-mondo.py
"""
import json, math, re, subprocess
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
RACCONTO, NOSTRI, LIBRERIE = 'assets/images/racconto/%s-900.webp', 'assets/images/nostri/%s.webp', 'assets/images/librerie/%s.webp'
CAMPO, SU = '#8DB9F5', '#0E1116'
PC, VA = 'Festival del Pensare Contemporaneo', 'Tlon Fest, Villa Ada'
VIENNA, ROMA, NY, MILANO = ('Vienna', 'Vienna', 'Viena'), ('Roma', 'Rome', 'Roma'), ('New York', 'New York', 'Nueva York'), ('Milano', 'Milan', 'Milán')
EV, LI, PO = 'eventi-festival', 'librerie', 'podcast'
# file, titolo (uno solo o it/en/es), didascalia, pagina
FOTO = [
    ('cavalli', 'Piacenza', PC, EV), ('ted-palco', VIENNA, 'TEDAI Vienna, 2026', EV), ('ny-sala', NY, 'The Botany of Wonder, 2026', EV), ('santiago', 'Santiago', 'Congreso Futuro, 2026', EV),
    ('ada-pubblico', ROMA, VA, EV), ('dargen', 'Dargen D’Amico', 'Piacenza, 2024', EV), ('hinton', 'Geoffrey Hinton', 'Vienna, 2026', EV), ('blu', MILANO, 'Lezioni di Meraviglia', EV),
    ('fabi-podcast', 'Niccolò Fabi', 'Meno per Meno', PO), ('ada-ventaglio', ROMA, VA, EV), ('gotico', 'Piacenza', PC, EV), ('ny-palco', NY, 'The Botany of Wonder, 2026', EV),
    ('maura', 'Maura Gancitano', 'Piacenza', '@maura-gancitano/'), ('ada-party', ROMA, VA, EV), ('piazza-sera', 'Piacenza', PC, EV), ('ted-lettere', VIENNA, 'TEDAI Vienna, 2026', EV),
    ('arisa', 'Arisa', 'Piacenza, 2024', EV), ('coppia', 'Andrea e Maura', '', 'il-progetto'), ('municipale', 'Piacenza', PC, EV), ('ny-pubblico', NY, 'The Botany of Wonder, 2026', EV),
    ('ada-palco', ROMA, VA, EV), ('fabi', 'Niccolò Fabi', PC, EV), ('piazza-palco', 'Piacenza', PC, EV), ('cumbre', 'Santiago', 'II Cumbre de Filosofía, 2026', EV),
    ('ada-libri', ROMA, VA, EV), ('piazza-pubblico', 'Piacenza', PC, EV), ('murubutu', 'Murubutu', PC, EV), ('ny-ombra', NY, 'The Botany of Wonder, 2026', EV),
]
STANZE = [('ostiense-sala', 'Libreria Teatro Tlon', ROMA), ('medici-loggia', 'Villa Medici', ROMA), ('giovanni-lettrice', 'Libreria Giovanni', ('Venezia', 'Venice', 'Venecia')),
          ('ostiense-scaffale', 'Libreria Teatro Tlon', ROMA), ('medici-bookshop', 'Villa Medici', ROMA), ('medici-villa', 'Villa Medici', ROMA), ('giovanni-tavolo', 'Libreria Giovanni', ('Venezia', 'Venice', 'Venecia'))]
LIBRI = ['105093', '103839', '107578', '106419', '96360', '103704', '91733', '108809', 'prompt-thinking', '106768', '107715', '103702', '104642', '5031', '103539', '1309', '58083', '8726']
FASCE = [13, -13, 39, -39, 65, -65]   # latitudini
ALTA, ARIA = 24.2, .035               # altezza delle tessere in gradi, distanza in radianti
LINGUE = [('index.html', '', '', 'Le idee, pensate insieme, possono creare <em>un mondo intero</em>'), ('index-en.html', '-en', 'en.html', 'Ideas, thought together, can create <em>a whole world</em>'),
          ('index-es.html', '-en', 'en.html', 'Las ideas, pensadas juntas, pueden crear <em>un mundo entero</em>')]
tre = lambda x: list(x) if isinstance(x, tuple) else [x] * 3


def misura(f):
    return tuple(map(int, subprocess.run(['magick', 'identify', '-format', '%w %h', str(RADICE / f)], capture_output=True, text=True, check=True).stdout.split()))


def pezzi():
    """Foto, stanze e libri alternati, così che ogni faccia del pianeta li abbia tutti."""
    home = (RADICE / 'index.html').read_text()
    def link(p):
        return ['./' + p[1:] + f for _, _, f, _ in LINGUE] if p[0] == '@' else ['./%s%s.html' % (p, s) for _, s, _, _ in LINGUE]
    a = [dict(f=RACCONTO % n, t=tre(t), d=tre(d), u=link(p)) for n, t, d, p in FOTO]
    b = [dict(f=LIBRERIE % n, t=tre(t), d=tre(d), u=link(LI)) for n, t, d in STANZE]
    c = []
    for i in LIBRI:
        m = re.search(r'<li><a href="([^"]+)"><img src="\./assets/images/nostri/%s\.webp".*?<strong>(.*?)</strong><span>(.*?)<b>(.*?)</b>' % i, home, re.S); assert m, i
        c.append(dict(f=NOSTRI % i, t=tre(m[2].replace('&#x27;', '’')), d=tre(re.sub('<[^>]+>', '', m[4])), u=tre(m[1].replace('&amp;', '&').replace('campaign=nostri', 'campaign=pianeta'))))
    fila = []
    while a or b or c:
        fila += a[:3] + c[:2] + b[:1]; a, c, b = a[3:], c[2:], b[1:]
    return fila


def main():
    P = pezzi()
    for p in P:
        w, h = misura(p['f']); p['a'] = min(1.5, w / h); p['w'], p['h'] = w, h
    # sulla sfera: ogni fascia si riempie finché c'è circonferenza, e l'aria avanzata si divide
    alta = math.radians(ALTA); posti = {f: [] for f in FASCE}; giro = lambda f: 2 * math.pi * math.cos(math.radians(f))
    occupa = lambda f: sum(p['a'] * alta + ARIA for p in posti[f]); resto = list(P)
    for f in FASCE:
        while resto and occupa(f) + resto[0]['a'] * alta + ARIA <= giro(f) + .02: posti[f].append(resto.pop(0))
        k = next((p for p in resto if occupa(f) + p['a'] * alta + ARIA <= giro(f) + .02), None)
        if k: resto.remove(k); posti[f].append(k)
    print('tessere', len(P) - len(resto), 'fuori', [p['f'] for p in resto])
    n = 0
    for j, f in enumerate(FASCE):
        aria = (giro(f) - sum(p['a'] * alta for p in posti[f])) / max(1, len(posti[f])); x = j * 1.1
        print(f, len(posti[f]), 'aria', round(aria, 3))
        for p in posti[f]:
            la = p['a'] * alta / math.cos(math.radians(f)); x += (la + aria / math.cos(math.radians(f)))
            p['s'] = [round(x - la / 2, 4), round(math.radians(f), 4), round(la, 4), round(alta, 4)]
    P = [p for p in P if 's' in p]
    # il foglio: righe di uguale altezza
    R, W, G = 448, 4096, 4; x = y = 0; opera = []
    for p in sorted(P, key=lambda p: -p['a']):
        w = round(p['a'] * R)
        if x + w > W: x, y = 0, y + R + G
        p['q'] = [x, y, w, R]; opera += ['(', str(RADICE / p['f']), '-resize', f'{w}x{R}^', '-gravity', 'center', '-extent', f'{w}x{R}', '+repage', ')', '-gravity', 'NorthWest', '-geometry', f'+{x}+{y}', '-composite']; x += w + G
    H = y + R
    for lato, q in ((4096, 74), (2048, 70), (1280, 58)):
        out = RADICE / f'assets/images/home/mondo-{lato}.webp'
        subprocess.run(['magick', '-size', f'{W}x{H}', 'xc:' + CAMPO, *opera, '-resize', f'{lato}x', '-strip', '-quality', str(q), str(out)], check=True); print(out.name, out.stat().st_size // 1024, 'KB')
    dati = [[*p['s'], *(round(v / d, 5) for v, d in zip((p['q'][0] + 1, p['q'][1] + 1, p['q'][0] + p['q'][2] - 1, p['q'][1] + R - 1), (W, H, W, H))), p['t'], p['d'], p['u']] for p in P]
    (RADICE / 'assets/data/mondo.json').write_text(json.dumps(dati, ensure_ascii=False, separators=(',', ':')) + '\n')
    for i, (file, _, _, titolo) in enumerate(LINGUE):
        f = RADICE / file; s = f.read_text()
        s = re.sub(r'<html lang="(\w+)"[^>]*>', lambda m: f'<html lang="{m[1]}" style="--campo:{CAMPO};--su-campo:{SU}">', s, count=1)
        if '<!-- apertura:inizio -->' not in s:
            descr = re.search(r'<p class="hero-desc">(.*?)</p>', s, re.S)[1]
            s = re.sub(r'    <section id="contenuto" class="hero">.*?</section>', lambda m: '<!-- apertura:inizio -->' + descr + '<!-- apertura:fine -->', s, count=1, flags=re.S)
        else:
            descr = re.search(r'<!-- apertura:inizio -->.*?<p class="cielo-dice">(.*?)</p>', s, re.S)[1]
        blocco = f'''<!-- apertura:inizio -->
<section id="contenuto" class="cielo" data-lingua="{i}"><div class="cielo-scena">
<noscript><img class="cielo-ferma" src="/assets/images/home/mondo.webp" alt="" width="1440" height="828"></noscript><canvas aria-hidden="true"></canvas>
<div class="cielo-testo"><h1>{titolo}</h1><p class="cielo-dice">{descr}</p></div>
<a class="cielo-voce" href="#" hidden><b></b><span></span></a>
</div></section>
<script src="/assets/js/mondo.js"></script>
<!-- apertura:fine -->'''
        s = re.sub(r'<!-- apertura:inizio -->.*?<!-- apertura:fine -->', lambda m: blocco, s, flags=re.S)
        s = re.sub(r"    \n    // Campo gravitazionale del titolo:.*?pointerup'.*?\}\)\(\);\n", '', s, flags=re.S)
        # il mondo deve apparire subito: tutto ciò che gli serve si chiede in testa alla pagina, col foglio piccolo; quello grande arriva dopo
        s = s.replace('<script src="./assets/js/mondo.js" defer></script>\n', '')
        if 'mondo-1280' not in s: s = s.replace('    <link rel="stylesheet" href="/assets/fonts/fonts.css">', '    <link rel="preload" as="image" href="/assets/images/home/mondo-1280.webp" fetchpriority="high">\n    <link rel="preload" as="fetch" href="/assets/data/mondo.json" crossorigin>\n    <link rel="preload" as="script" href="/assets/js/mondo.js">\n    <link rel="stylesheet" href="/assets/fonts/fonts.css">', 1)
        f.write_text(s)


if __name__ == '__main__':
    main()
