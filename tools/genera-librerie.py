# -*- coding: utf-8 -*-
"""Librerie, in italiano e in inglese: tre porte, tre stanze.

Fotografie in assets/images/librerie/ (dalla libreria media dello shop; i crediti di Villa Medici vengono dai nomi dei file originali).
Stile in racconto.css, movimento in racconto.js. Uso: python3 tools/genera-librerie.py
"""
import html, importlib.util, os, subprocess

QUI = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(QUI)
sp = importlib.util.spec_from_file_location('racconto', os.path.join(QUI, 'genera-racconto.py')); R = importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
L, e = R.L, html.escape
MAPPE = 'https://maps.google.com/?q='
# ancora, nome, dove, colore, testo sul colore, foto della porta (e punto che resta al centro), descrizione, dati, mappa, stanze (file, descrizione, credito, centro)
LUOGHI = [
    ('ostiense', 'Libreria Teatro Tlon', L('Roma, Ostiense', 'Rome, Ostiense'), '#F0A04B', '#0E1116', ('ostiense-tavolo', '40% 50%'),
     L('Il quartier generale, inaugurato il 2 ottobre 2016. Oltre ai libri delle migliori case editrici italiane, la libreria teatro ospita ogni giorno conferenze, seminari, spettacoli e lezioni. Il luogo dove Tlon ha preso forma, dove le idee prendono corpo e le parole diventano incontri.',
       'Our headquarters, inaugurated on October 2, 2016. Beyond books from the finest Italian publishers, the theater-bookstore hosts daily conferences, seminars, performances, and lectures. The place where Tlon took shape, where ideas come to life and words become encounters.'),
     [(L('Indirizzo', 'Address'), L('Via Federico Nansen, 14<br>00154 Roma', 'Via Federico Nansen, 14<br>00154 Rome')), (L('Orari', 'Hours'), L('Lunedì 10:00 – 14:30<br>Martedì – sabato 10:00 – 19:30', 'Monday 10:00 AM – 2:30 PM<br>Tuesday – Saturday 10:00 AM – 7:30 PM')),
      (L('Contatti', 'Contact'), L(*['<a href="mailto:libreriateatro@tlon.it">libreriateatro@tlon.it</a><br><a href="tel:+390645653446">+39 06 4565 3446</a>'] * 2))], 'Via+Federico+Nansen+14+Roma',
     [('ostiense-sala', L('La sala con i libri e le piante appese al soffitto', 'The room with books and hanging plants'), '', '50% 50%'), ('ostiense-tavolo', L('Il tavolo dei libri e la parete di scaffali', 'The book table and the wall of shelves'), '', '40% 50%'),
      ('ostiense-scaffale', L('Libri di costa e di piatto sugli scaffali di legno', 'Books on the wooden shelves'), '', '60% 50%'), ('ostiense-banco', L('Il banco della libreria', 'The bookstore counter'), '', '50% 50%')]),
    ('villa-medici', 'Villa Medici', L('Roma, Pincio', 'Rome, Pincio'), '#14619A', '#FFFFFF', ('medici-loggia', '51% 50%'),
     L('Villa Medici, fulcro della vita culturale romana ed europea, si trova sulla collina del Pincio, nel cuore di Roma. È sede dell’Académie de France à Rome. La selezione del bookshop è a cura della Libreria Tlon: arte, architettura, pensiero e bellezza in uno dei luoghi più straordinari della città eterna.',
       'Villa Medici, the heart of Roman and European cultural life, stands on the Pincian Hill in the center of Rome. It is home to the Académie de France à Rome. The bookshop’s selection is curated by Libreria Tlon: art, architecture, thought, and beauty in one of the most extraordinary places in the Eternal City.'),
     [(L('Indirizzo', 'Address'), L('Viale della Trinità dei Monti, 1<br>00187 Roma', 'Viale della Trinità dei Monti, 1<br>00187 Rome')), (L('Orari', 'Hours'), L('Mercoledì – lunedì<br>10:00 – 19:00', 'Wednesday – Monday<br>10:00 AM – 7:00 PM')),
      (L('Villa', 'Villa'), L(*['<a href="https://villamedici.it">villamedici.it</a>'] * 2))], 'Viale+della+Trinit%C3%A0+dei+Monti+1+Roma',
     [('medici-villa', L('La facciata di Villa Medici sul giardino, con l’obelisco', 'The garden façade of Villa Medici, with the obelisk'), 'Claudia Gori', '34% 50%'), ('medici-loggia', L('Gli scaffali blu del bookshop sotto le volte', 'The bookshop’s blue shelves beneath the vaults'), 'Daniele Molajoli', '51% 50%'),
      ('medici-bookshop', L('La parete blu del bookshop con le borse e i libri', 'The blue wall of the bookshop with bags and books'), 'Daniele Molajoli', '46% 50%')]),
    ('giovanni', 'Libreria Giovanni', L('Venezia, Fondazione Querini Stampalia', 'Venice, Fondazione Querini Stampalia'), '#C3DAD6', '#0E1116', ('giovanni-lettrice', '40% 60%'),
     L('All’interno della prestigiosa Fondazione Querini Stampalia, a due passi da Piazza San Marco. La libreria ospita una selezione di oggetti e libri d’arte, oltre a offrire un’ampia scelta di libri in lingua straniera. Un punto di riferimento culturale nella Venezia più autentica, dove bellezza e pensiero si incontrano da secoli.',
       'Inside the prestigious Fondazione Querini Stampalia, steps away from Piazza San Marco. The bookstore features a curated selection of art objects and books, along with an extensive collection of titles in foreign languages. A cultural reference point in authentic Venice, where beauty and thought have met for centuries.'),
     [(L('Indirizzo', 'Address'), L('Campo Santa Maria Formosa, 5252<br>30122 Venezia', 'Campo Santa Maria Formosa, 5252<br>30122 Venice')), (L('Orari', 'Hours'), L('Martedì – domenica<br>10:00 – 18:00', 'Tuesday – Sunday<br>10:00 AM – 6:00 PM')),
      (L('Contatti', 'Contact'), L(*['<a href="mailto:tlon@querinistampalia.org">tlon@querinistampalia.org</a><br><a href="https://querinistampalia.org">querinistampalia.org</a>'] * 2))], 'Campo+Santa+Maria+Formosa+5252+Venezia',
     [('giovanni-sala', L('La Libreria Giovanni, con l’indicazione per l’Area Scarpa', 'Libreria Giovanni, with the sign to the Area Scarpa'), '', '60% 50%'), ('giovanni-lettrice', L('Una lettrice davanti alla parete delle riviste e dei libri d’arte', 'A reader at the wall of magazines and art books'), '', '40% 50%'),
      ('giovanni-tavolo', L('Il tavolo dei libri, con le insegne scritte a mano', 'The book table with its handwritten signs'), '', '60% 50%'), ('giovanni-scarpa', L('L’Area Scarpa della Fondazione Querini Stampalia', 'The Area Scarpa at Fondazione Querini Stampalia'), '', '50% 50%')]),
]


def foto(n, alt, centro='50% 50%', extra=' loading="lazy"'):
    p = 'assets/images/librerie/%s.webp' % n
    w, h = subprocess.run(['magick', 'identify', '-format', '%w %h', os.path.join(SITE, p)], capture_output=True, text=True, check=True).stdout.split()
    return '<img src="./%s" width="%s" height="%s" alt="%s" style="object-position:%s" decoding="async"%s>' % (p, w, h, e(alt), centro, extra)


def pagina(l):
    suf = '' if l == 'it' else '-en'
    porte = ''.join('<a class="porta" href="#%s" style="--c:%s;--n:%d"><span class="nome"><b>%s</b>%s</span><span class="vano">%s</span></a>' % (a, c, i, nome, dove[l], foto(f, '', cen, '')) for i, (a, nome, dove, c, su, (f, cen), *_) in enumerate(LUOGHI))
    o = ['<section class="porte"><div class="capo"><h1>%s</h1><p>%s</p></div><div class="tre">%s</div></section>' % (
        L('Librerie', 'Bookstores')[l], L('Luoghi dove i libri accadono. Dove il pensiero si incontra, si scontra, si trasforma. Teatri della meraviglia.', 'Places where books happen. Where thought meets, clashes, transforms. Theaters of wonder.')[l], porte)]
    o.append('<section class="soglia"><p class="accende">%s</p><p class="entra">%s</p></section>' % (
        L('In una libreria si entra per cercare un libro e si esce avendo trovato qualcuno: sé stessi, trasformati.', 'You enter a bookstore looking for a book and leave having found someone: yourself, transformed.')[l],
        L('Le librerie Tlon sono spazi di possibilità. Ospitano conferenze, seminari, spettacoli, lezioni. Custodiscono le migliori case editrici italiane e straniere. Soprattutto, sono luoghi dove il caso, quello buono, quello che cambia la vita, può ancora accadere.',
          'Tlon bookstores are spaces of possibility. They host conferences, seminars, performances, lectures. They house the finest Italian and international publishers. Above all, they are places where chance, the good kind, the life-changing kind, can still happen.')[l]))
    for a, nome, dove, c, su, _, testo, dati, mappa, stanze in LUOGHI:
        figure = ''.join('<figure>%s%s</figure>' % (foto(f, alt[l], cen), '<figcaption>%s %s</figcaption>' % (L('Foto di', 'Photo by')[l], cr) if cr else '') for f, alt, cr, cen in stanze)
        o.append('<section class="stanza" id="%s" style="--c:%s;--su:%s;--n:%d"><div class="stanza-scena"><div class="stanza-dice"><div><p class="dove">%s</p><h2>%s</h2></div><div><p>%s</p><dl>%s</dl><a class="vai" href="%s">%s</a></div></div><div class="stanza-foto">%s</div></div></section>' % (
            a, c, su, len(stanze), dove[l], nome, testo[l], ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (k[l], v[l]) for k, v in dati), MAPPE + mappa, L('Come arrivare', 'Directions')[l], figure))
    o.append('<section class="venite"><div class="dice"><h2 class="entra">%s</h2><div><p>%s</p><nav aria-label="%s"><a class="vai" href="https://shop.tlon.it/?utm_source=tlon.it&amp;utm_medium=librerie">%s</a><a class="vai" href="./eventi-festival%s.html">%s</a><a class="vai" href="./contatti/%s">%s</a></nav></div></div><div class="foto scorre">%s</div></section>' % (
        L('Vieni a <b>trovarci</b>', 'Come <b>visit</b>')[l], L('I libri aspettano. Le idee fermentano. Gli incontri accadono. E quando sei lontano, c’è lo shop.', 'The books await. Ideas ferment. Encounters happen. And when you are far away, there is the shop.')[l], L('Continua', 'Continue')[l],
        L('Lo shop online', 'The online shop')[l], suf, L('Eventi', 'Events')[l], '' if l == 'it' else 'en.html', L('Contatti', 'Contact')[l], foto('ostiense-ragazzi', L('Gli scaffali della Libreria Teatro Tlon, con i libri per bambini e il biliardino', 'The shelves of Libreria Teatro Tlon, with the children’s books and the foosball table')[l])))
    return '\n'.join(o)


for l, f in (('it', 'librerie.html'), ('en', 'librerie-en.html')):
    R.scrivi(f, pagina(l), 'og-progetto')
