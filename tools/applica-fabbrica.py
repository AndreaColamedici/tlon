#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""«La fabbrica della bellezza» (Maura Gancitano, Rizzoli, 3 novembre 2026) nella home
e nella pagina di Maura, in tutte le lingue. Idempotente.

- home (index, index-en, index-es): il libro prende il posto di «In evidenza»; Botanica
  della meraviglia scende fra «I nuovi libri di Andrea e Maura» (che diventano tre);
- maura-gancitano/en|es|zh/index.html: una scheda in testa alla striscia dei libri.

Le pagine maura-gancitano/index.html e en.html le scrive tools/genera-ritratti.py.

Uso:  python3 tools/applica-fabbrica.py
"""
import io, os, re, html

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MINI = 'fabbricabellezza/'
COPERTINA = 'fabbricabellezza/img/copertina-750.webp'   # 750×961


T = {
 'it': dict(label='Nuovo libro · Rizzoli, dal 3 novembre', autori='Maura Gancitano',
            sotto='L’invenzione del corpo perfetto dalla fotografia all’intelligenza artificiale',
            testo='Trecentoventi pagine e centosessantanove immagini: un secolo e mezzo di sguardi, dal dagherrotipo alle immagini generate, e la domanda su quando abbiamo smesso di riconoscerci. In libreria dal 3 novembre 2026, con le presentazioni in sei città.',
            cta='Il libro e le tappe', eti='Il nuovo libro', tappe='Le presentazioni', credito='In copertina: Ewa Juszkiewicz, Lady with a Mirror (after Elisabeth Vigée Le Brun), 2026',
            nuovi='I nuovi libri di Andrea e Maura', bot_desc='Come possiamo andare avanti quando tutto crolla? Un’indagine sullo spirito umano che documenta le pratiche di resistenza culturale tra le crepe dell’apocalisse.',
            bot_titolo='Botanica della meraviglia', scopri='Scopri', mini='../fabbricabellezza/', meta='Rizzoli 2026', libro_sotto='L’invenzione del corpo perfetto dalla fotografia all’intelligenza artificiale'),
 'en': dict(label='New book · Rizzoli, from 3 November', autori='Maura Gancitano',
            sotto='The invention of the perfect body, from photography to artificial intelligence',
            testo='Three hundred and twenty pages and one hundred and sixty-nine images: a century and a half of gazes, from the daguerreotype to generated images, and the question of when we stopped recognising ourselves. In bookshops from 3 November 2026, with launches in six cities.',
            cta='The book and the dates', eti='The new book', tappe='Launches', credito='Cover: Ewa Juszkiewicz, Lady with a Mirror (after Elisabeth Vigée Le Brun), 2026',
            nuovi='The new books by Andrea and Maura', bot_desc='How can we move forward when everything collapses? An investigation into the human spirit documenting practices of cultural resistance in the cracks of the apocalypse.',
            bot_titolo='Botany of Wonder', scopri='Discover', mini='../fabbricabellezza/', meta='Rizzoli 2026', libro_sotto='The invention of the perfect body, from photography to artificial intelligence'),
 'es': dict(label='Nuevo libro · Rizzoli, desde el 3 de noviembre', autori='Maura Gancitano',
            sotto='La invención del cuerpo perfecto, de la fotografía a la inteligencia artificial',
            testo='Trescientas veinte páginas y ciento sesenta y nueve imágenes: un siglo y medio de miradas, del daguerrotipo a las imágenes generadas, y la pregunta de cuándo dejamos de reconocernos. En librerías desde el 3 de noviembre de 2026, con presentaciones en seis ciudades.',
            cta='El libro y las fechas', eti='El nuevo libro', tappe='Presentaciones', credito='Portada: Ewa Juszkiewicz, Lady with a Mirror (after Elisabeth Vigée Le Brun), 2026',
            nuovi='Los nuevos libros de Andrea y Maura', bot_desc='¿Cómo podemos seguir adelante cuando todo se derrumba? Una investigación sobre el espíritu humano que documenta las prácticas de resistencia cultural entre las grietas del apocalipsis.',
            bot_titolo='Botánica de la maravilla', scopri='Descubre', mini='../fabbricabellezza/', meta='Rizzoli 2026', libro_sotto='La invención del cuerpo perfecto, de la fotografía a la inteligencia artificial'),
 'zh': dict(meta='Rizzoli 2026', mini='../../fabbricabellezza/'),
}
MINI_NUOVE = '../../fabbricabellezza/'
E = lambda s: html.escape(s, quote=True)
FRECCIA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg>'


# ---------------------------------------------------------------- home
def home(f, lang):
    t = T[lang]; p = os.path.join(SITE, f); s = io.open(p, encoding='utf-8').read()
    blocco = ('        <a href="./%s" class="evidenza-main reveal">\n'
              '            <div class="evidenza-main-visual">\n'
              '                <div class="evidenza-book-frame">\n'
              '                    <img src="./%s" alt="La fabbrica della bellezza" class="evidenza-book-cover" width="750" height="961" loading="lazy" decoding="async">\n'
              '                </div>\n'
              '                <div class="evidenza-book-glow"></div>\n'
              '            </div>\n'
              '            <div class="evidenza-main-content">\n'
              '                <span class="evidenza-label">%s</span>\n'
              '                <h3 class="evidenza-main-title">La fabbrica della bellezza</h3>\n'
              '                <p class="evidenza-authors">%s · %s</p>\n'
              '                <p class="evidenza-excerpt">%s</p>\n'
              '                <span class="evidenza-cta">%s %s</span>\n'
              '            </div>\n'
              '        </a>') % (MINI, COPERTINA, E(t['label']), E(t['autori']), E(t['sotto']), E(t['testo']), E(t['cta']), FRECCIA)
    s, n1 = re.subn(r'        <a href="[^"]*" class="evidenza-main reveal">.*?\n        </a>', lambda m: blocco, s, count=1, flags=re.S)
    assert n1 == 1, f
    # Botanica fra i nuovi libri, se non c'è già
    if 'botanica.jpg' not in s:
        carta = ('            <a href="https://shop.tlon.it/prodotto/botanica-della-meraviglia-andrea-colamedici-maura-gancitano/" class="uu-card">\n'
                 '                <div class="uu-cover">\n'
                 '                    <img src="./assets/libri/botanica.jpg" alt="Botanica della meraviglia" width="667" height="1000" loading="lazy" decoding="async">\n'
                 '                </div>\n'
                 '                <div class="uu-info">\n'
                 '                    <h3 class="uu-title">%s</h3>\n'
                 '                    <p class="uu-author">Maura Gancitano · Andrea Colamedici</p>\n'
                 '                    <p class="uu-desc">%s</p>\n'
                 '                    <span class="uu-cta">%s %s</span>\n'
                 '                </div>\n'
                 '            </a>\n') % (E(t['bot_titolo']), E(t['bot_desc']), E(t['scopri']), FRECCIA)
        s, n2 = re.subn(r'(<div class="ultime-uscite ultime-uscite--due reveal"[^>]*>\n\s*<p class="ultime-uscite-label">[^<]*</p>\n\s*<div class="ultime-uscite-grid">\n)',
                        lambda m: m.group(1).replace(' ultime-uscite--due', '') + carta, s, count=1)
        assert n2 == 1, f
    io.open(p, 'w', encoding='utf-8').write(s); print(f, 'home: libro in evidenza')


def maura_nuova(f, lang):
    p = os.path.join(SITE, f); s = io.open(p, encoding='utf-8').read()
    if 'fabbricabellezza/img/copertina' in s: print(f, 'già presente'); return
    alt = {'en': 'Cover of La fabbrica della bellezza by Maura Gancitano', 'es': 'Portada de La fabbrica della bellezza de Maura Gancitano', 'zh': 'La fabbrica della bellezza 封面 — Maura Gancitano'}[lang]
    meta = {'en': 'Rizzoli 2026 &middot; new', 'es': 'Rizzoli 2026 &middot; novedad', 'zh': 'Rizzoli 2026 &middot; 新书'}[lang]
    carta = ('        <a href="%s" class="book-card">\n'
             '            <div class="book-cover-inner"><img src="../../%s" alt="%s" width="750" height="961" loading="lazy"></div>\n'
             '            <div class="book-title">La fabbrica della bellezza</div>\n'
             '            <div class="book-meta">%s</div>\n'
             '        </a>\n') % (MINI_NUOVE, COPERTINA, E(alt), meta)
    s, n = re.subn(r'(<div class="book-strip">\n)', lambda m: m.group(1) + carta, s, count=1)
    assert n == 1, f
    io.open(p, 'w', encoding='utf-8').write(s); print(f, 'scheda aggiunta')


def main():
    for f, lang in (('index.html', 'it'), ('index-en.html', 'en'), ('index-es.html', 'es')): home(f, lang)
    for f, lang in (('maura-gancitano/en/index.html', 'en'), ('maura-gancitano/es/index.html', 'es'), ('maura-gancitano/zh/index.html', 'zh')): maura_nuova(f, lang)


if __name__ == '__main__':
    main()
