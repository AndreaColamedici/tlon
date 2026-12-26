# -*- coding: utf-8 -*-
"""Le pagine di Andrea e di Maura (IT, EN): due racconti gemelli.

Biografie, podcast, attività e curriculum stanno in tools/ritratti.json; libri, traduzioni e palchi qui sotto.
Le fotografie sono quelle di tools/genera-racconto.py, lo stile in racconto.css, il movimento in racconto.js.
Uso: python3 tools/genera-ritratti.py
"""
import html, importlib.util, json, os, re

QUI = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(QUI)
sp = importlib.util.spec_from_file_location('racconto', os.path.join(QUI, 'genera-racconto.py')); R = importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
L, foto, nastro, e = R.L, R.foto, R.nastro, html.escape
TESTI = json.load(open(os.path.join(QUI, 'ritratti.json')))
SHOP = 'https://shop.tlon.it/prodotto/%s/?utm_source=tlon.it&amp;utm_medium=ritratti'

# copertina in assets/images/nostri, titolo, sottotitolo, nota, editore, colore del campo, larghezza e altezza, link allo shop, pagina
LIBRI = {
    'andrea': [
        ('107578', 'Arcipelago delle realtà', None, None, 'UTET, 2026', '#2C6C98', 700, 1098, 'arcipelago-delle-realta-andrea-colamedici', None),
        ('prompt-thinking', 'Prompt Thinking', L('A Critique of Generative Reason', 'A Critique of Generative Reason'), L('come Jianwei Xun', 'as Jianwei Xun'), 'Polity Press, 2026', '#F2639B', 326, 500, None, L('https://andreacolamedici.com/prompt-thinking.html', 'https://andreacolamedici.com/prompt-thinking.html')),
        ('105093', 'Ipnocrazia', L('Trump, Musk e la nuova architettura della realtà', 'Trump, Musk and the New Architecture of Reality'), L('come Jianwei Xun', 'as Jianwei Xun'), 'Tlon, 2025', '#17171F', 710, 1000, 'ipnocrazia-trump-musk-e-la-nuova-architettura-della-realta-janwei-xun', L('../ipnocrazia.html', '../ipnocrazia-en.html')),
        ('104642', 'L’algoritmo di Babele', L('Storie e miti dell’intelligenza artificiale', 'Stories and Myths of Artificial Intelligence'), L('con Simone Arcagni', 'with Simone Arcagni'), 'Solferino, 2024', '#B8322A', 595, 900, 'l-algoritmo-di-babele-storia-e-miti-dell-intelligenza-artificiale-andrea-colamedici-simone-arcagni', None),
        ('58083', 'Il codice del mito', L('Il sogno di Platone e l’incubo dell’Occidente', 'Plato’s Dream and the Nightmare of the West'), None, 'Mursia, 2019', '#F5C400', 406, 614, 'il-codice-del-mito-il-sogno-di-platone-e-lincubo-delloccidente-andrea-colamedici', None)],
    'maura': [
        ('108809', 'La fabbrica della bellezza', L('L’invenzione del corpo perfetto dalla fotografia all’intelligenza artificiale', 'The invention of the perfect body, from photography to artificial intelligence'), L('In copertina: Ewa Juszkiewicz, Lady with a Mirror (after Elisabeth Vigée Le Brun), 2026', 'On the cover: Ewa Juszkiewicz, Lady with a Mirror (after Elisabeth Vigée Le Brun), 2026'), 'Rizzoli, 2026', '#2B4A8C', 940, 1400, 'la-fabbrica-della-bellezza-linvenzione-del-corpo-perfetto-dalla-fotografia-allintelligenza-artificiale-maura-gancitano-autografato', L('../fabbricabellezza/', '../fabbricabellezza/')),
        ('107715', 'Animali narrativi', L('Perché non possiamo smettere di credere alle storie', 'Why We Cannot Stop Believing in Stories'), None, 'Marsilio, 2026', '#C3DAD6', 700, 1014, 'animali-narrativi-maura-gancitano', None),
        ('103839', 'Erotica dei sentimenti', L('Per una nuova educazione sentimentale', 'For a New Emotional Education'), None, 'Einaudi, 2024', '#F0A04B', 412, 680, 'erotica-dei-sentimenti-maura-gancitano', None),
        ('103539', 'Perché studiare filosofia (non) è noioso', L(None, 'Why Studying Philosophy Is (Not) Boring'), 'Ora buca', 'Mondadori, 2024', '#B9A5E6', 246, 350, 'perche-studiare-filosofia-non-e-noioso-maura-gancitano', None),
        ('96360', 'Specchio delle mie brame', L('La prigione della bellezza', 'The Prison of Beauty'), 'Premio Rapallo 2022', 'Einaudi, 2022', '#D9573A', 408, 614, 'specchio-delle-mie-brame-maura-gancitano', None)],
}
INSIEME = [('106419', 'Botanica della meraviglia', 'HarperCollins, 2025', 'botanica-della-meraviglia-andrea-colamedici-maura-gancitano'), ('106768', 'Ma chi me lo fa fare?', 'HarperCollins, 2023', 'ma-chi-me-lo-fa-fare-paperback-andrea-colamedici-maura-gancitano'),
           (None, 'Il gioco del pensiero', 'Zanichelli, 2022', None), ('91733', 'L’alba dei nuovi dèi', 'Mondadori, 2021', 'lalba-dei-nuovi-dei-andrea-colamedici-maura-gancitano'),
           ('103702', 'Prendila con filosofia', 'HarperCollins, 2021', 'prendila-con-filosofia-paperback-andrea-colamedici-maura-gancitano'), ('103704', 'Liberati della brava bambina', 'HarperCollins, 2019', 'liberati-della-brava-bambina-paperback-maura-gancitano-andrea-colamedici'),
           ('8726', 'La società della performance', 'Tlon, 2018', 'la-societa-della-performance-maura-gancitano-andrea-colamedici'), ('5031', 'Lezioni di meraviglia', 'Tlon, 2017', 'lezioni-di-meraviglia-andrea-colamedici-maura-gancitano'),
           ('1309', 'Tu non sei Dio', 'Tlon, 2016', 'tu-non-sei-dio-andrea-colamedici-maura-gancitano')]
# lingua (codice): nome proprio, nome in italiano e inglese
LINGUE = {'es': ('Español', L('Spagnolo', 'Spanish')), 'zh-Hans': ('中文', L('Cinese', 'Chinese')), 'ko': ('한국어', L('Coreano', 'Korean')), 'fr': ('Français', L('Francese', 'French')), 'en': ('English', L('Inglese', 'English')),
          'pt': ('Português', L('Portoghese', 'Portuguese')), 'ro': ('Română', L('Rumeno', 'Romanian')), 'pl': ('Polski', L('Polacco', 'Polish')), 'zh-Hant': ('繁體中文', L('Cinese, Taiwan', 'Chinese, Taiwan'))}
CORSO = L('in corso', 'forthcoming')
# titolo, sì/no già uscita, eventuale nota
TRADOTTI = {
    'andrea': [('es', [('Ipnocrazia', 1), ('Prendila con filosofia', 1), ('Botanica della meraviglia', 0)]), ('zh-Hans', [('Prendila con filosofia', 1), ('Liberati della brava bambina', 1), ('La società della performance', 0), ('Ma chi me lo fa fare?', 0)]),
               ('en', [('Ipnocrazia', 1), ('L’alba dei nuovi dèi', 0)]), ('fr', [('Ipnocrazia', 1), ('Botanica della meraviglia', 0)]), ('ko', [('Prendila con filosofia', 1), ('Liberati della brava bambina', 1)]), ('pl', [('Prendila con filosofia', 1)])],
    'maura': [('es', [('Specchio delle mie brame', 1), ('Prendila con filosofia', 1), ('Perché studiare filosofia (non) è noioso', 1), ('Botanica della meraviglia', 0)]),
              ('zh-Hans', [('Specchio delle mie brame', 1), ('Prendila con filosofia', 1), ('Liberati della brava bambina', 1), ('La società della performance', 0), ('Ma chi me lo fa fare?', 0)]), ('zh-Hant', [('Specchio delle mie brame', 1)]),
              ('ko', [('Specchio delle mie brame', 1), ('Prendila con filosofia', 1), ('Liberati della brava bambina', 1)]), ('pt', [('Specchio delle mie brame', 1)]), ('ro', [('Specchio delle mie brame', 1)]), ('pl', [('Prendila con filosofia', 1)]),
              ('en', [('Botanica della meraviglia', L('edizione limitata, Salotto NYC 2026; diritti in lingua inglese disponibili', 'limited edition, Salotto NYC 2026; English-language rights available'))]), ('fr', [('Specchio delle mie brame', 0), ('Botanica della meraviglia', 0)])],
}
NY = ('ny-palco', L('New York', 'New York'), L('The Botany of Wonder, Salotto, febbraio 2026.', 'The Botany of Wonder, Salotto, February 2026.'), L('Andrea e Maura leggono al Salotto di New York', 'Andrea and Maura reading at Salotto, New York'))
MILANO = ('blu', L('Milano', 'Milan'), L('Lezioni di Meraviglia, Teatro Carcano.', 'Lezioni di Meraviglia, Teatro Carcano.'), L('Andrea e Maura sul palco, nella luce blu', 'Andrea and Maura on stage in blue light'))
ROMA = ('ada-palco', L('Roma', 'Rome'), L('Tlon Fest, Villa Ada.', 'Tlon Fest, Villa Ada.'), L('Andrea e Maura sul palco del Tlon Fest', 'Andrea and Maura on the Tlon Fest stage'))
PALCHI = {
    'andrea': [('ted-palco', L('Vienna', 'Vienna'), L('TEDAI Vienna, ottobre 2026, con «AI & Cognitive Sovereignty».', 'TEDAI Vienna, October 2026, with “AI & Cognitive Sovereignty”.'), L('Andrea Colamedici sul palco di TEDAI Vienna', 'Andrea Colamedici on the TEDAI Vienna stage')),
               R.TAPPE[1], ('hinton', L('Con Geoffrey Hinton', 'With Geoffrey Hinton'), L('In conversazione con il Nobel per la Fisica, Hofburg di Vienna, 2026.', 'In conversation with the Nobel laureate in Physics, Hofburg, Vienna, 2026.'), R.TAPPE[4][3]), NY,
               ('arisa', L('Piacenza', 'Piacenza'), L('Con Arisa, Festival del Pensare Contemporaneo, 2024.', 'With Arisa, Festival del Pensare Contemporaneo, 2024.'), L('Andrea Colamedici e Arisa sul palco di Piacenza', 'Andrea Colamedici and Arisa on stage in Piacenza')), MILANO, ROMA],
    'maura': [('maura', L('Piacenza', 'Piacenza'), L('Festival del Pensare Contemporaneo.', 'Festival del Pensare Contemporaneo.'), L('Maura Gancitano parla al microfono al Festival del Pensare Contemporaneo', 'Maura Gancitano speaking at the Festival del Pensare Contemporaneo')), NY,
              ('ted-lettere', L('Vienna', 'Vienna'), L('Con Andrea a TEDAI Vienna, ottobre 2026.', 'With Andrea at TEDAI Vienna, October 2026.'), R.TAPPE[0][3]), MILANO, ROMA],
}
CHI = {
    'andrea': dict(cart='andrea-colamedici', nome=('Andrea', 'Colamedici'), forma='1', occhio='.5,.43', campo='#F2639B', anelli='#FFFFFF,#F5C400,#8DB9F5,#F2639B', img='andrea-colamedici', mis=(2400, 1792), pos='50% 0%', piccola='andrea-colamedici-800.jpg 800w', palco='#0E1116', lingue='#F5C400',
        dice=L('Filosofo, editore e artista. Co-fondatore di Tlon, si occupa di filosofia dell’intelligenza artificiale, teoria dei media e <a href="../cimiterologia.html">cimiterologia</a>.', 'Philosopher, publisher and artist. Co-founder of Tlon, he works on philosophy of artificial intelligence, media theory and <a href="../cimiterologia-en.html">cemetery studies</a>.'),
        fatti=[L('Roma, 1987', 'Rome, 1987'), L('Presidente di GenIA, AI Hub dell’AANT', 'President of GenIA, AI Hub at AANT'), L('Direttore filosofico, Festival del Pensare Contemporaneo', 'Philosophical Director, Festival del Pensare Contemporaneo'), L('Direttore filosofico, Carnevale di Putignano', 'Philosophical Director, Carnevale di Putignano')]),
    'maura': dict(cart='maura-gancitano', nome=('Maura', 'Gancitano'), forma='.8', occhio='.48,.43', campo='#C9A6FF', anelli='#FFF7E3,#F0A04B,#2FD58A,#C9A6FF', img='maura-gancitano', mis=(1333, 2000), pos='50% 24%', piccola='maura-gancitano-600.jpg 600w', palco='#0E1116', lingue='#2FD58A',
        dice=L('Filosofa, pedagogista e scrittrice. Co-fondatrice di Tlon, si occupa di parità di genere, educazione sentimentale, spazi pubblici digitali, comunicazione e progettazione culturale.', 'Philosopher, pedagogue and writer. Co-founder of Tlon, she works on gender equality, emotional education, digital public spaces, communication and cultural planning.'),
        fatti=[L('Mazara del Vallo, 1985', 'Mazara del Vallo, 1985'), L('Direttrice filosofica, Festival del Pensare Contemporaneo', 'Philosophical Director, Festival del Pensare Contemporaneo'), L('Premio Rapallo 2022', 'Premio Rapallo 2022')]),
}


def chiaro(c):
    f = lambda x: x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4
    lum = sum(k * f(int(c[i:i + 2], 16) / 255) for k, i in ((.2126, 1), (.7152, 3), (.0722, 5)))
    return '#0E1116' if (lum + .05) / .0556 >= 1.05 / (lum + .05) else '#FFFFFF'


def ritratto(chi, sizes, extra=' loading="lazy"'):
    c = CHI[chi]
    return '<img src="/assets/images/%s.jpg" srcset="/assets/images/%s, /assets/images/%s.jpg %dw" sizes="%s" width="%d" height="%d" alt="%s" style="object-position:%s"%s>' % (
        c['img'], c['piccola'], c['img'], c['mis'][0], sizes, *c['mis'], ' '.join(c['nome']), c['pos'], extra)


def pagina(chi, l):
    c, d, t = CHI[chi], TESTI['%s-%s' % (chi, l)], (lambda x: x[l] if isinstance(x, dict) else x)
    altro = 'maura' if chi == 'andrea' else 'andrea'
    o = ['<section class="occhio" style="--c:%s;--su:%s" data-anelli="%s" data-forma="%s" data-centro="%s"><div class="occhio-scena">%s<canvas aria-hidden="true"></canvas><h1><span>%s</span> <b>%s</b></h1></div></section>' % (
        c['campo'], chiaro(c['campo']), c['anelli'], c['forma'], c['occhio'], ritratto(chi, '100vw', ' fetchpriority="high"'), *c['nome'])]
    o.append('<section class="presenta"><p class="grande entra">%s</p><ul class="entra">%s</ul><div class="bio">%s</div></section>' % (
        t(c['dice']), ''.join('<li>%s</li>' % t(f) for f in c['fatti']), ''.join('<p class="entra">%s</p>' % p for p in d['bio'])))
    # i libri: un campo per volta, che spazza lo schermo
    pag = []
    for img, ti, sotto, nota, ed, col, w, h, shop, link in LIBRI[chi]:
        vai = ('<a class="vai" href="%s">%s</a>' % (SHOP % shop, t(L('Vai al libro nello shop', 'See the book in the shop'))) if shop else '') + ('<a class="vai" href="%s">%s</a>' % (t(link), t(L('La pagina del libro', 'About the book'))) if link else '')
        pag.append('<article class="pagina" style="--c:%s;--su:%s"><div class="dice"><h3%s>%s</h3><div>%s<p class="ed"><b>%s</b>%s</p><p class="vie">%s</p></div></div><div class="cop"><img src="/assets/images/nostri/%s.webp" width="%d" height="%d" style="--h:%dpx" alt="%s" loading="lazy"></div></article>' % (
            col, chiaro(col), ' class="lungo"' if len(ti) > 30 else '', e(ti), '<p class="sotto">%s</p>' % e(t(sotto)) if t(sotto) else '', e(ed), '<br>%s' % e(t(nota)) if nota else '', vai, img, w, h, round(h * 1.3), e(t(L('Copertina di %s', 'Cover of %s')) % ti)))
    o.append('<section class="libri" style="--n:%d"><div class="testa"><h2 class="entra">%s</h2></div><div class="sfoglia"><div class="sfoglia-scena">%s</div></div></section>' % (len(pag), t(L('I <b>libri</b>', 'The <b>books</b>')), ''.join(pag)))
    extra = [('solo', 'La responsabilità della rivolta', 'Tlon, 2021', 'la-responsabilita-della-rivolta-miguel-benasayag-andrea-colamedici')] if chi == 'andrea' else []
    fig = []
    for img, ti, ed, shop in INSIEME + extra:
        cop = '<img src="/assets/images/nostri/%s.webp" alt="" loading="lazy">' % img if img and img != 'solo' else '<div class="solo"%s aria-hidden="true">%s</div>' % (' style="background:#1F5B57"' if img else '', ti)
        q = '%s<figcaption><b>%s</b>%s%s</figcaption>' % (cop, e(ti), e(ed), t(L(', con Miguel Benasayag', ', with Miguel Benasayag')) if img == 'solo' else '')
        fig.append('<figure>%s</figure>' % ('<a href="%s">%s</a>' % (SHOP % shop, q) if shop else q))
    o.append('<section class="scaffale"><div class="testa"><h2 class="entra">%s</h2></div>%s</section>' % (t(L('Scritti <b>insieme</b>', 'Written <b>together</b>')) if chi == 'andrea' else t(L('Scritti con <b>Andrea</b>', 'Written with <b>Andrea</b>')), nastro(fig)))
    if chi == 'andrea':
        o.append('<section class="caso"><div class="onde scorre" aria-hidden="true"></div><div class="testa"><h2 class="entra">%s</h2><p class="entra">%s</p><p class="entra"><a class="vai" href="%s">%s</a></p></div><p class="hanno">%s</p>%s</section>' % (
            t(L('Un filosofo cinese che <b>non esiste</b>', 'A Chinese philosopher who <b>does not exist</b>')),
            t(L('Ipnocrazia è un libro firmato da un filosofo cinese che non esiste. Una performance narrativa che ha attraversato i confini tra finzione e verità, diventando oggetto di dibattito sulla stampa internazionale. Il primo esperimento filosofico dell’era dell’intelligenza artificiale.', 'Ipnocrazia is a book signed by a Chinese philosopher who does not exist. A narrative performance that crossed the boundaries between fiction and truth, becoming the subject of debate in the international press. The first philosophical experiment of the artificial intelligence era.')),
            t(L('../ipnocrazia.html', '../ipnocrazia-en.html')), t(L('Scopri l’esperimento', 'Discover the experiment')), t(L('Ne hanno scritto', 'Featured in')), nastro(['<span>%s</span>' % x for x in ('El País', 'Le Monde', 'Libération', 'Corriere della Sera', 'La Stampa')] * 3, cls='nastro testate')))
    else:
        o.append('<section class="caso specchio"><div class="testa"><h2 class="entra">%s</h2><p class="entra">%s</p><p class="entra">%s</p></div><blockquote><p class="accende">%s</p><footer>Maura Gancitano, <cite>Specchio delle mie brame</cite>, Einaudi, 2022</footer></blockquote></section>' % (
            t(L('Perché non ci sentiamo <b>mai abbastanza?</b>', 'Why do we <b>never feel enough?</b>')),
            t(L('Un’indagine filosofica sulla dittatura della bellezza e sul rapporto tra corpo, identità e potere. Perché il corpo delle donne è diventato un campo di battaglia? Maura Gancitano esplora le radici culturali e filosofiche di un’ossessione contemporanea, offrendo strumenti per liberarsene.', 'A philosophical investigation into the tyranny of beauty and the relationship between body, identity and power. Why have women’s bodies become a battlefield? Maura Gancitano explores the cultural and philosophical roots of a contemporary obsession, offering tools to break free from it.')),
            t(L('«Specchio delle mie brame» è tradotto in sette lingue e ha vinto il Premio Rapallo 2022, ex aequo con Bianca Pitzorno.', '“Specchio delle mie brame” has been translated into seven languages and won the Premio Rapallo 2022, ex aequo with Bianca Pitzorno.')),
            t(L('«Il corpo femminile è diventato il luogo in cui si gioca una partita che non riguarda mai davvero le donne, ma il potere di chi le guarda.»', '“The female body has become the place where a game is played that never really concerns women, but the power of those who look at them.”'))))
    righe = ''
    for cod, lib in TRADOTTI[chi]:
        nome, tr = LINGUE[cod]
        righe += '<li><div class="nome" lang="%s">%s</div><div class="tr"><span>%s</span>%s</div></li>' % (cod, nome, t(tr), ''.join('<b>%s%s</b>' % (e(a), '' if b == 1 else ' <i>%s</i>' % (t(CORSO) if b == 0 else t(b))) for a, b in lib))
    o.append('<section class="mondi" style="--c:%s"><div class="testa"><h2 class="entra">%s</h2></div><ul>%s</ul></section>' % (c['lingue'], t(L('Tradotto <b>in</b>' if chi == 'andrea' else 'Tradotta <b>in</b>', 'Translated <b>into</b>')), righe))
    o.append('<section class="viaggio notte"><div class="scena"><div class="rotaia"><div class="tappa apre"><h2>%s</h2><p><a class="vai" href="%s">%s</a></p></div>%s</div></div></section>' % (
        t(L('Sui <b>palchi</b>', 'On <b>stage</b>')), t(L('../eventi-festival.html', '../eventi-festival-en.html')), t(L('Tutti gli eventi', 'All events')),
        ''.join('<figure class="tappa"><div class="foto">%s</div><h3>%s</h3><figcaption>%s</figcaption></figure>' % (foto(n, t(al), '(max-width: 900px) 90vw, 80vw'), t(tit), e(t(de))) for n, tit, de, al in PALCHI[chi])))
    o.append('<section class="ascolta"><div class="foto scorre">%s</div><div class="dice"><h2 class="entra">%s</h2><ul>%s</ul><a class="vai" href="%s">%s</a></div></section>' % (
        foto('fabi-podcast', t(L('Andrea, Maura e Niccolò Fabi durante la registrazione di Meno per Meno', 'Andrea, Maura and Niccolò Fabi recording Meno per Meno')), '(max-width: 900px) 100vw, 42vw'), t(L('In <b>voce</b>', 'Out <b>loud</b>')),
        ''.join('<li class="entra"><h3>%s</h3><p class="con">%s</p><p>%s</p></li>' % tuple(x) for x in d['podcast']), t(L('../podcast.html', '../podcast-en.html')), t(L('Tutti i podcast', 'All the podcasts'))))
    if chi == 'andrea':
        o.append('<section class="altrove"><div class="testa"><h2 class="entra">%s</h2></div><div class="griglia">%s</div></section>' % (t(L('E <b>poi</b>', 'And <b>then</b>')), ''.join('<article class="entra"><h3>%s</h3><p>%s</p></article>' % tuple(x) for x in d['attivita'])))
    else:
        dett = ''.join('<details%s><summary>%s</summary><div>%s</div></details>' % (' open' if i == 2 else '', tit, ''.join(('<h3>%s</h3>' % g if g else '') + '<ul>%s</ul>' % ''.join('<li><span>%s</span><span>%s</span></li>' % (a, b) for a, b in voci) for g, voci in gr)) for i, (tit, gr) in enumerate(d['cv']))
        o.append('<section class="altrove"><div class="testa"><h2 class="entra">%s</h2></div>%s</section>' % (t(L('Insegnare, <b>scrivere, dirigere</b>', 'Teaching, <b>writing, directing</b>')), dett))
    g = CHI[altro]
    o.append('<section class="gemella" style="--c:%s"><a href="../%s/%s"><span class="foto">%s</span><span class="n">%s <b>%s</b></span></a></section>' % (g['campo'], g['cart'], '' if l == 'it' else 'en.html', ritratto(altro, '(max-width: 900px) 100vw, 50vw'), *g['nome']))
    return '\n'.join(o).replace('./assets/', '/assets/')


for chi in CHI:
    for l, f in (('it', 'index.html'), ('en', 'en.html')):
        p = '%s/%s' % (CHI[chi]['cart'], f)
        R.scrivi(p, pagina(chi, l), 'og-progetto')
        q = os.path.join(SITE, p); s = open(q).read()
        s = re.sub(r'\s*<link rel="stylesheet" href="/assets/fonts/fabbrica.css">|\s*<noscript>\s*(?:<style>.*?</style>)?\s*</noscript>', '', s.split('<main')[0], flags=re.S) + '<main' + s.split('<main', 1)[1]
        open(q, 'w').write(s)
