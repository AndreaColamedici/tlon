# -*- coding: utf-8 -*-
"""Il guscio comune di Tlon: porta una pagina interna nel sistema di tools/MASTER.md.

`applica(html, percorso)` fa tre cose, ed è idempotente:
1. riscrive il foglio di stile della pagina con i token della casa (fondo chiaro,
   inchiostro, rosso segnale, Bricolage e Plex) e ne toglie testata, menu, cursore e piede;
2. collega assets/css/casa.css, dove quelle parti stanno una volta sola;
3. mette testata e piede unici, con il passaggio allo shop.
Lo stesso casa.css è la base del foglio dello shop (tools/shop/).

Uso: python3 tools/tema_interno.py            applica a tutte le pagine interne e alle home
Lo importa anche genera_comune.py per news e press.
"""
import io, os, re, sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOP = 'https://shop.tlon.it/'
INTERNE = [b + s + '.html' for b in ('edizioni', 'formazione', 'eventi-festival', 'il-progetto', 'librerie',
                                     'ricerca', 'podcast', 'ipnocrazia', 'ilpod') for s in ('', '-en')]
INTERNE += ['news.html', 'press.html', 'press-en.html', 'privacy.html']
INTERNE += [d + f for d in ('contatti/', 'maura-gancitano/', 'andrea-colamedici/') for f in ('index.html', 'en.html')]
# Il colore della testata viene da una copertina vera del catalogo; accanto, la fotografia quando c'è.
CAMPI = {
    'il-progetto': ('#F5C400', ''), 'formazione': ('#C9A6FF', ''), 'eventi-festival': ('#FF7A59', 'home/ilpod-teatro.jpg'),
    'podcast': ('#35C9BE', ''), 'news': ('#FF7A59', ''), 'press': ('#8DB9F5', ''), 'ricerca': ('#2FD58A', ''),
    'librerie': ('#F0A04B', 'home/libreria-1.jpg'), 'contatti/index': ('#F59AC8', ''), 'contatti/en': ('#F59AC8', ''),
    'ilpod': ('#35C9BE', ''), 'ipnocrazia': ('#F0A04B', ''),
}


def campo(s, percorso):
    c = CAMPI.get(re.sub(r'(-en)?\.html$', '', percorso))
    if not c:
        return s
    foto = ";--foto:url('/assets/images/%s')\" data-foto=\"" % c[1] if c[1] else ''
    return re.sub(r'<body[^>]*>', lambda m: '<body data-campo="" style="--campo:%s%s">' % (c[0], foto), s, count=1)


VOCI = {
    'it': [('il-progetto.html', 'Il Progetto'), ('andrea-colamedici/', 'Colamedici'), ('maura-gancitano/', 'Gancitano'),
           ('edizioni.html', 'Edizioni'), ('formazione.html', 'Formazione'), ('eventi-festival.html', 'Eventi'),
           ('contatti/', 'Contatti')],
    'en': [('il-progetto-en.html', 'The Project'), ('andrea-colamedici/en.html', 'Colamedici'),
           ('maura-gancitano/en.html', 'Gancitano'), ('edizioni-en.html', 'Publishing'),
           ('formazione-en.html', 'Education'), ('eventi-festival-en.html', 'Events'), ('contatti/en.html', 'Contact')],
}
T = {
    'it': dict(menu='Apri il menu', motto='Un pianeta immaginario. Che esiste.', home='', col=[
        ('Progetto', [('il-progetto.html', 'Chi siamo'), ('librerie.html', 'Librerie'), ('contatti/', 'Contatti'), ('privacy.html', 'Privacy')]),
        ('Pensare', [('eventi-festival.html', 'Eventi'), ('podcast.html', 'Podcast'), ('enciclopedia/', 'Enciclopedia'), ('https://www.tlonletter.it', 'Tlonletter')]),
        ('Leggere', [('edizioni.html', 'Edizioni Tlon'), (SHOP + 'catalogo/casa-editrice/', 'Il catalogo'), (SHOP + 'autori/', 'Autori'), (SHOP, 'Shop')])],
        sede='Sede legale'),
    'en': dict(menu='Open menu', motto='An imaginary planet. That exists.', home='index-en.html', col=[
        ('Project', [('il-progetto-en.html', 'About'), ('librerie-en.html', 'Bookshops'), ('contatti/en.html', 'Contact'), ('privacy.html', 'Privacy')]),
        ('Think', [('eventi-festival-en.html', 'Events'), ('podcast-en.html', 'Podcasts'), ('press-en.html', 'Press'), ('https://www.tlonletter.it', 'Tlonletter')]),
        ('Read', [('edizioni-en.html', 'Edizioni Tlon'), (SHOP + 'catalogo/casa-editrice/', 'Catalogue'), (SHOP + 'autori/', 'Authors'), (SHOP, 'Shop')])],
        sede='Registered office'),
}


# ---------------------------------------------------------------- css

def regole(css):
    """Divide un foglio in blocchi (selettore, corpo, annidato) rispettando le graffe."""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    i, n, out = 0, len(css), []
    while i < n:
        a = css.find('{', i)
        if a < 0:
            break
        sel = css[i:a].strip()
        liv, j = 1, a + 1
        while j < n and liv:
            liv += {'{': 1, '}': -1}.get(css[j], 0)
            j += 1
        out.append((sel, css[a + 1:j - 1]))
        i = j
    return out


COMUNI = re.compile(r'^(?:header|nav\b|\.logo|\.lang-switch|\.hamburger|\.mobile-menu|\.cursor|#canvas-bg|footer|\.footer'
                    r'|\.skip-link|:root|::selection|\*$|html$|body$|img$|a$|:focus-visible)')
PULSANTE = re.compile(r'btn|button|submit|filtro|badge|play|dot|::before|::after|indicat|punto|timeline-(?:dot|marker)|line\b')


def dichiarazioni(sel, corpo):
    corpo = re.sub(r'url\("data:[^"]*"\)', 'none', corpo)
    d = [x.strip() for x in corpo.split(';') if ':' in x]
    puls = bool(PULSANTE.search(sel))
    display = "Instrument Serif" in corpo
    pieno = puls and re.search(r'background(?:-color)?:\s*(?:var\(--(?:nero|ottanio)\)|#0a0a0a)', corpo)
    # pulsante bianco su fondo nero: sul fondo chiaro diventa pieno d'inchiostro
    if puls and re.search(r'background(?:-color)?:\s*var\(--bianco\)', corpo) and re.search(r'(?<!-)color:\s*var\(--nero\)', corpo):
        corpo = re.sub(r'(background(?:-color)?:\s*)var\(--bianco\)', r'\1var(--NERO)', corpo)
        corpo = re.sub(r'((?<!-)color:\s*)var\(--nero\)', r'\1var(--bianco)', corpo).replace('--NERO', '--nero')
        d, pieno = [x.strip() for x in corpo.split(';') if ':' in x], True
    # le parole giganti in filigrana erano decorazione: via
    if re.search(r'(?<![-\w])color:\s*(?:rgba\([^)]*,\s*0?\.0\d*\s*\)|transparent)', corpo) and re.search(r'font-size:[^;]*(?:vw|1\drem|2\drem)', corpo):
        return 'display: none'
    out = []
    for x in d:
        p, v = [y.strip() for y in x.split(':', 1)]
        v = v.replace('var(--ottanio-scuro)', 'var(--segnale-scuro)').replace('var(--ottanio)', 'var(--segnale)')
        v = re.sub(r'#2a6b6b', 'var(--segnale)', v, flags=re.I)
        if p == 'font-family':
            v = 'var(--display)' if 'Instrument Serif' in v else 'var(--testo)' if 'Inter' in v else v
        elif p == 'font-style' and v == 'italic' and (display or re.search(r'(?: em| span|title|titolo|nome|name|num|value)', sel)):
            v = 'normal'
        elif p == 'letter-spacing':
            m = re.match(r'([\d.]+)em', v)
            if m and float(m.group(1)) > 0.14:
                v = '0.14em'
        elif p == 'font-size':
            m = re.match(r'(0?\.\d+)rem', v)
            if m and float(m.group(1)) < 0.75:
                v = '0.75rem'
        elif p in ('box-shadow', 'text-shadow', 'backdrop-filter', '-webkit-backdrop-filter', 'mix-blend-mode'):
            continue
        elif p == 'border-radius' and '50%' not in v:
            v = '0'
        elif p in ('background', 'background-color', 'background-image'):
            if 'gradient' in v:
                if 'rgba(0,0,0,0.8)' not in v:      # il velo sotto il testo sulle foto resta
                    v = 'var(--segnale)' if re.search(r'\b(?:width|height):\s*[12]px', corpo) else 'none'
            elif not pieno:
                v = re.sub(r'var\(--nero\)|#0a0a0a|#111\b|#1a1a1a|#f[58a]f[58a]f[58a]|var\(--crema\)', 'var(--fondo)', v)
                v = v.replace('var(--bianco)', 'var(--foglio)')
                v = re.sub(r'rgba\(\s*255,\s*255,\s*255,\s*0?\.0\d+\s*\)', 'var(--foglio)', v)
                v = re.sub(r'rgba\(\s*42,\s*107,\s*107,[^)]*\)', 'var(--foglio)', v)
                if v == 'var(--segnale)' and not puls:
                    v = 'var(--foglio)'
        elif p.startswith('border'):
            v = re.sub(r'rgba\((?:\s*255,\s*255,\s*255|\s*42,\s*107,\s*107|\s*0,\s*0,\s*0),[^)]*\)|var\(--grigio-chiaro\)', 'var(--linea)', v)
            v = re.sub(r'var\(--(?:bianco|nero)\)', 'var(--inchiostro)', v)
        elif p in ('color', 'fill', 'stroke'):
            if pieno:
                v = re.sub(r'var\(--(?:bianco|crema)\)|#fff(?:fff)?\b', 'var(--fondo)', v)
            else:
                m = re.match(r'rgba\(\s*255,\s*255,\s*255,\s*([\d.]+)\s*\)', v)
                if m:
                    a = float(m.group(1))
                    v = 'var(--linea)' if a <= .2 else 'var(--nebbia)' if a < .5 else 'var(--grafite)'
                v = re.sub(r'rgba\(\s*42,\s*107,\s*107,[^)]*\)', 'var(--linea)', v)
                v = re.sub(r'var\(--(?:bianco|nero|crema)\)|#fff(?:fff)?\b|#0a0a0a', 'var(--inchiostro)', v)
                v = v.replace('var(--grigio-chiaro)', 'var(--linea)').replace('var(--grigio)', 'var(--grafite)')
        v = re.sub(r'rgba\(\s*42,\s*107,\s*107,', 'rgba(199,43,44,', v)
        out.append(p + ': ' + v)
    return '; '.join(out)


def ritema(css):
    out = []
    for sel, corpo in regole(css):
        if sel.startswith(('@media', '@supports')):
            dentro = ritema(corpo)
            if dentro:
                out.append(sel + ' {\n' + dentro + '\n}')
        elif sel.startswith('@'):
            out.append(sel + ' {' + corpo.strip() + '}')
        else:
            buoni = [s.strip() for s in sel.split(',') if not COMUNI.match(s.strip())]
            corpo = dichiarazioni(sel, corpo)
            if buoni and corpo:
                out.append(', '.join(buoni) + ' { ' + corpo + '; }')
    return '\n'.join(out)


# ---------------------------------------------------------------- markup

def guscio(lang, su, attiva, switch):
    t = T[lang]
    u = lambda h: h if h.startswith('http') else su + h
    voci = ''.join('<a href="%s"%s>%s</a>' % (u(h), ' aria-current="page"' if h == attiva else '', n) for h, n in VOCI[lang])
    shop = '<a class="nav-shop" href="%s">Shop</a>' % SHOP
    passaggio = '<a class="casa-passaggio" href="%s"><span>%s </span>shop</a>' % (SHOP, 'Vai allo' if lang == 'it' else 'Visit the')
    lingue = '<div class="lang-switch">%s</div>' % switch if switch else ''
    testa = ('<header class="casa-testa">\n<a href="%s" class="logo"><img src="%sassets/images/tlon-logo.png" alt="Tlon" width="112" height="28"></a>\n'
             '<nav>%s</nav>\n%s\n%s\n<div class="hamburger" id="hamburger" role="button" tabindex="0" aria-label="%s" '
             'aria-expanded="false" aria-controls="mobileMenu"><span></span><span></span><span></span></div>\n</header>'
             % (su + t['home'], su, voci, lingue, passaggio, t['menu']))
    menu = ('<div class="mobile-menu" id="mobileMenu">%s%s%s</div>'
            % (voci, shop, '<div class="mobile-menu-lang">%s</div>' % switch if switch else ''))
    col = ''.join('<div class="footer-col"><h3>%s</h3>%s</div>'
                  % (n, ''.join('<a href="%s">%s</a>' % (u(h), x) for h, x in vv)) for n, vv in t['col'])
    piede = ('<footer class="casa-piede">\n<div class="footer-grid">\n<div><div class="footer-brand">TLON</div>'
             '<p class="footer-tagline">%s</p></div>\n<div class="footer-links">%s</div>\n</div>\n<div class="footer-bottom">\n'
             '<p>© 2026 Tlon Srl | %s: Via Federico Nansen, 14 — 00154 Roma | P.IVA: 13583341006</p>\n'
             '<div class="footer-social"><a href="https://www.instagram.com/tlon.it/">Instagram</a>'
             '<a href="https://www.facebook.com/associazionetlon">Facebook</a>'
             '<a href="https://www.youtube.com/c/AssociazioneTlon/videos">YouTube</a></div>\n</div>\n</footer>'
             % (t['motto'], col, t['sede']))
    return testa, menu, piede


def div_intero(s, i):
    """Fine del <div> che comincia in i, contando gli annidati."""
    liv = 0
    for m in re.finditer(r'<div\b|</div>', s[i:]):
        liv += 1 if m.group(0) != '</div>' else -1
        if not liv:
            return i + m.end()
    raise ValueError('div non chiuso')


CASA = '<link rel="stylesheet" href="/assets/css/casa.css">'


def applica(s, percorso):
    lang = 'en' if re.search(r'(?:-en|/en)\.html$', percorso) else 'it'
    su = '../' if '/' in percorso else './'
    m = re.search(r'<div class="lang-switch">(.*?)</div>', s, re.S)
    switch = re.sub(r'\s*\n\s*', '', m.group(1)).strip() if m else ''
    testa, menu, piede = guscio(lang, su, percorso.replace('index.html', ''), switch)

    if CASA not in s:
        s = re.sub(r'\n?[ \t]*<link rel="stylesheet" href="[./]*/tlonletter\.css">', '', s)
        testo = s.index('<body')
        capo = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda k: k.group(1) + '\n' + ritema(k.group(2)) + '\n' + k.group(3), s[:testo], flags=re.S)
        capo = capo.replace('</head>', CASA + '\n</head>')
        s = capo + s[testo:]
    a = re.search(r'<header\b.*?</header>', s, re.S)
    s = s[:a.start()] + testa + s[a.end():]
    i = s.index('<div class="mobile-menu"')
    s = s[:i] + menu + s[div_intero(s, i):]
    p = list(re.finditer(r'<footer\b.*?</footer>', s, re.S))[-1]
    return campo(s[:p.start()] + piede + s[p.end():], percorso)


if __name__ == '__main__':
    for p in INTERNE:
            path = os.path.join(SITE, p)
            if not os.path.exists(path):
                print('manca', p)
                continue
            s = io.open(path, encoding='utf-8').read()
            n = applica(s, p)
            if n != s:
                io.open(path, 'w', encoding='utf-8').write(n)
                print('aggiornata', p)
