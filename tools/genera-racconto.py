# -*- coding: utf-8 -*-
"""Il Progetto ed Eventi, in italiano e in inglese: le pagine raccontate per fotografie. Nelle tre home, il volo.

Riscrive il <main> delle quattro pagine (testata, Tlonletter e piede restano quelli di tema_interno.py).
Stile in assets/css/racconto.css, movimento in assets/js/racconto.js, fotografie in assets/images/racconto/
(due misure, 900 e 1800). Per aggiungere un luogo: una riga in ANNO, e se c'è la foto il suo nome.
Uso: python3 tools/genera-racconto.py
"""
import html, json, os, re

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = './assets/images/racconto/'
MIS = json.load(open(os.path.join(SITE, 'assets/images/racconto/misure.json')))
e = html.escape


def foto(n, alt='', sizes='100vw', extra=' loading="lazy"'):
    (w1, h1), (w2, h2) = MIS[n]
    src = '%s%s-900.webp %dw' % (IMG, n, w1) + (', %s%s-1800.webp %dw' % (IMG, n, w2) if w2 > w1 else '')
    return '<img src="%s%s-1800.webp" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s" decoding="async"%s>' % (
        IMG, n, src, sizes, w2, h2, e(alt), extra)


def L(it, en):
    return {'it': it, 'en': en}


def nastro(voci, verso=1, cls='nastro'):
    return '<div class="%s" data-verso="%d"><div class="rotaia">%s</div></div>' % (cls, verso, ''.join(voci))


FILM = ('<video data-film muted loop playsinline preload="none" poster="%spiazza-sera-1800.webp" src="%spiazza.mp4" '
        'aria-label="%s"></video>')
FILM_ALT = L('Momenti del Festival del Pensare Contemporaneo 2024 in piazza Cavalli, a Piacenza',
             'Moments from the 2024 Festival del Pensare Contemporaneo in Piazza Cavalli, Piacenza')

# ------------------------------------------------------------------ Il Progetto

TAPPE = [
    ('ted-lettere', L('Vienna', 'Vienna'), L('TEDAI Vienna, ottobre 2026. Andrea sul palco della Hofburg con «AI & Cognitive Sovereignty».', 'TEDAI Vienna, October 2026. Andrea on stage at the Hofburg with “AI & Cognitive Sovereignty”.'), L('Andrea Colamedici e Maura Gancitano dietro le grandi lettere rosse TED', 'Andrea Colamedici and Maura Gancitano behind the large red TED letters')),
    ('santiago', L('Santiago del Cile', 'Santiago, Chile'), L('Congreso Futuro e II Cumbre de Filosofía, gennaio 2026.', 'Congreso Futuro and the 2nd Cumbre de Filosofía, January 2026.'), L('Andrea Colamedici sul palco del Congreso Futuro', 'Andrea Colamedici on stage at Congreso Futuro')),
    ('ny-sala', L('New York', 'New York'), L('The Botany of Wonder, Salotto, febbraio 2026.', 'The Botany of Wonder, Salotto, February 2026.'), L('Andrea e Maura davanti al pubblico di New York', 'Andrea and Maura before the audience in New York')),
    ('cavalli', L('Piacenza', 'Piacenza'), L('Festival del Pensare Contemporaneo, piazza Cavalli.', 'Festival del Pensare Contemporaneo, Piazza Cavalli.'), L('Piazza Cavalli piena di pubblico, la sera', 'Piazza Cavalli full of people in the evening')),
    ('hinton', L('La conversazione', 'The conversation'), L('Andrea e Geoffrey Hinton, Nobel per la Fisica, alla Hofburg di Vienna.', 'Andrea with Geoffrey Hinton, Nobel laureate in Physics, at the Hofburg in Vienna.'), L('Geoffrey Hinton e Andrea Colamedici in conversazione', 'Geoffrey Hinton and Andrea Colamedici in conversation')),
    ('ada-pubblico', L('Roma', 'Rome'), L('Tlon Fest, tre giorni di musica e pensiero a Villa Ada.', 'Tlon Fest, three days of music and thought at Villa Ada.'), L('Il pubblico del Tlon Fest al tramonto', 'The Tlon Fest audience at sunset')),
]
COSE = [
    ('#C9A6FF', 'fabi-podcast', L('Scuola di filosofia', 'School of philosophy'), L('Corsi, seminari, podcast. La filosofia come strumento per vivere meglio e pensare criticamente la contemporaneità. Il podcast Scuola di Filosofie è tra i più ascoltati in Italia. Pensare Europeo nasce in collaborazione con il Parlamento Europeo, Meno per Meno con Niccolò Fabi su RaiPlaySound.', 'Courses, seminars, podcasts. Philosophy as a tool for living better and thinking critically about the contemporary world. The podcast Scuola di Filosofie is among the most listened to in Italy. Pensare Europeo was created in collaboration with the European Parliament, Meno per Meno with Niccolò Fabi on RaiPlaySound.'), L('./podcast.html', './podcast-en.html'), L('I podcast', 'The podcasts'), L('Andrea, Maura e Niccolò Fabi durante la registrazione di Meno per Meno', 'Andrea, Maura and Niccolò Fabi recording Meno per Meno')),
    ('#8DB9F5', 'ada-libri', L('Casa editrice', 'Publishing house'), L('Edizioni Tlon nasce nel febbraio 2016. Pubblichiamo filosofia (Planetari Big), studi di genere (Numeri Primi), attualità (Soglie, Urano), pamphlet (Dardi), pratiche spirituali (Radici), romanzi (Finzioni), poesia (Controcielo). Tra i titoli di punta, Storia dell’amore materno di Élisabeth Badinter.', 'Edizioni Tlon was founded in February 2016. We publish philosophy (Planetari Big), gender studies (Numeri Primi), current affairs (Soglie, Urano), pamphlets (Dardi), spiritual practices (Radici), novels (Finzioni), poetry (Controcielo).'), L('./edizioni.html', './edizioni-en.html'), L('Le edizioni', 'The books'), L('I libri di Tlon su un banco, alla luce del tramonto', 'Tlon books on a table in the evening light')),
    ('#F0A04B', 'libreria', L('Librerie', 'Bookshops'), L('Il 2 ottobre 2016 apre la Libreria Teatro Tlon in via Federico Nansen 14, quartiere Ostiense di Roma. Dal 2021 al 2026 abbiamo gestito Tlon Aleph, il bookshop della Galleria Nazionale d’Arte Moderna e Contemporanea; gestiamo il bookshop di Villa Medici. A Venezia, la Libreria Giovanni alla Fondazione Querini Stampalia.', 'On October 2, 2016, the Libreria Teatro Tlon opened at Via Federico Nansen 14 in Rome’s Ostiense district. From 2021 to 2026 we ran Tlon Aleph, the bookshop of the National Gallery of Modern and Contemporary Art; we run the Villa Medici bookshop. In Venice, the Libreria Giovanni at the Fondazione Querini Stampalia.'), L('./librerie.html', './librerie-en.html'), L('Le librerie', 'The bookshops'), L('Una libreria di Tlon', 'A Tlon bookshop')),
    ('#FF7A59', 'FILM', L('Festival ed eventi', 'Festivals and events'), L('Direzione filosofica del Festival del Pensare Contemporaneo di Piacenza e del Carnevale di Putignano. Ideatori de Il Pod — Italian Podcast Awards, della Festa della Filosofia, di Prendiamola con Filosofia. Portiamo il pensiero dove può accadere l’imprevisto.', 'Philosophical direction of the Festival del Pensare Contemporaneo in Piacenza and the Carnival of Putignano. Creators of Il Pod — Italian Podcast Awards, the Festa della Filosofia, and Prendiamola con Filosofia. We bring thought where the unexpected can happen.'), L('./eventi-festival.html', './eventi-festival-en.html'), L('Gli eventi', 'The events'), None),
    ('#2FD58A', 'intervento', L('Formazione', 'Education'), L('Percorsi formativi su filosofia, IA, diversity & inclusion, educazione sentimentale, senso del lavoro. Andrea insegna Social Media Theory alla IULM e Comunicazione Multimediale allo IED. Collaboriamo con aziende, istituzioni e università italiane e internazionali.', 'Educational programs on philosophy, AI, diversity & inclusion, emotional education, and the meaning of work. We collaborate with companies, institutions, and universities in Italy and internationally.'), L('./formazione.html', './formazione-en.html'), L('La formazione', 'Education'), L('Andrea Colamedici durante un intervento', 'Andrea Colamedici giving a talk')),
]
N = './assets/images/nostri/%s.webp'
STORIA = [
    ('2015', None, L('L’inizio', 'The beginning'), L('Nasce Tlon con una serie di eventi culturali a Roma. Il nome viene dal racconto di Borges: un pianeta immaginario che diventa reale a forza di essere pensato.', 'Tlon is born with a series of cultural events in Rome. The name comes from Borges’ story: an imaginary planet that becomes real by being thought into existence.')),
    ('2016', N % 1309, L('Edizioni e Libreria', 'Publishing and Bookstore'), L('Nascono Edizioni Tlon, a febbraio, e la Libreria Teatro in via Federico Nansen 14, il 2 ottobre. Ad aprile esce il primo libro scritto a quattro mani da Maura e Andrea: «Tu non sei Dio».', 'Edizioni Tlon is founded in February, the Libreria Teatro opens in Via Federico Nansen 14 on October 2. In April the first book Maura and Andrea wrote together comes out: “Tu non sei Dio” (You Are Not God).')),
    ('2018', N % 8726, L('La società della performance', 'The Performance Society'), L('Il saggio che prosegue la linea di Guy Debord e Byung-Chul Han. La filosofia di Tlon inizia a prendere forma come critica della contemporaneità.', 'Tlon’s philosophy begins to take shape as a critique of contemporaneity, along the line of Guy Debord and Byung-Chul Han.')),
    ('2019', N % 103704, L('Liberati della brava bambina', 'Free Yourself from the Good Girl'), L('Il libro con HarperCollins diventa un caso editoriale. Inizia la collaborazione con i grandi editori. I libri vengono tradotti in cinese, coreano, spagnolo, portoghese, polacco.', 'The book with HarperCollins becomes a publishing phenomenon. The collaboration with major publishers begins. Books are translated into Chinese, Korean, Spanish, Portuguese, Polish.')),
    ('2020', N % 103702, L('Prendiamola con Filosofia', 'Take It with Philosophy'), L('Durante il lockdown organizziamo la maratona online con centinaia di ospiti tra filosofi, artisti, musicisti. Nasce anche la Festa della Filosofia alla Triennale di Milano.', 'During lockdown we organize the online marathon with hundreds of guests including philosophers, artists and musicians. The Festa della Filosofia at the Milan Triennale is also born.')),
    ('2021', N % 91733, L('Tlon Aleph', 'Tlon Aleph'), L('Apre il bookshop alla Galleria Nazionale d’Arte Moderna e Contemporanea di Roma. Esce «L’alba dei nuovi dèi» con Mondadori. Scuola di Filosofie diventa uno dei podcast più ascoltati su Audible Italia.', 'The bookshop at the National Gallery of Modern and Contemporary Art in Rome opens. “L’alba dei nuovi dèi” (The Dawn of the New Gods) is published with Mondadori. Scuola di Filosofie becomes one of the most listened-to podcasts on Audible Italy.')),
    ('2022', N % 96360, L('Il Pod e Premio Rapallo', 'Il Pod and the Rapallo Prize'), L('Nasce Il Pod — Italian Podcast Awards. Maura vince il Premio Rapallo con «Specchio delle mie brame» (Einaudi), ex aequo con Bianca Pitzorno.', 'Il Pod — Italian Podcast Awards is born. Maura wins the Rapallo Prize with “Specchio delle mie brame” (Einaudi), tied with Bianca Pitzorno.')),
    ('2023', 'gotico', L('Festival del Pensare', 'Festival of Contemporary Thinking'), L('Inizia la direzione filosofica del Festival del Pensare Contemporaneo di Piacenza. Tlon diventa un progetto nazionale. Esce «Ma chi me lo fa fare?», sul senso del lavoro.', 'The philosophical direction of the Festival del Pensare Contemporaneo in Piacenza begins. Tlon becomes a national project. “Ma chi me lo fa fare?”, on the meaning of work, is published.')),
    ('2025', N % 105093, L('Ipnocrazia', 'Hypnocracy'), L('Il libro di Andrea, firmato inizialmente dal filosofo cinese Jianwei Xun, viene rivelato come performance narrativa. Discusso sulla stampa internazionale e tradotto in francese, spagnolo, inglese. Nello stesso anno esce «Botanica della meraviglia», il nuovo libro insieme.', 'Andrea’s book, initially signed by the fictional Chinese philosopher Jianwei Xun, is revealed as a narrative performance. Discussed in the international press and translated into French, Spanish and English. In the same year “Botanica della meraviglia”, the new book together, comes out.')),
    ('2026', 'ted-palco', L('Il mondo', 'The world'), L('«Prompt Thinking» esce con Polity Press, «La fabbrica della bellezza» con Rizzoli, «Animali narrativi» con Marsilio, «Arcipelago delle realtà» con UTET. Da Santiago del Cile a Vienna, da New York a Pechino.', '“Prompt Thinking” is published by Polity Press, “La fabbrica della bellezza” by Rizzoli, “Animali narrativi” by Marsilio, “Arcipelago delle realtà” by UTET. From Santiago to Vienna, from New York to Beijing.')),
]
LIBRI = [('2016', 'Tu non sei Dio', 'Tlon', 1309), ('2017', 'Lezioni di meraviglia', 'Tlon', 5031), ('2018', 'La società della performance', 'Tlon', 8726),
         ('2019', 'Liberati della brava bambina', 'HarperCollins', 103704), ('2021', 'Prendila con filosofia', 'HarperCollins', 103702),
         ('2021', 'L’alba dei nuovi dèi', 'Mondadori', 91733), ('2022', 'Il gioco del pensiero', 'Zanichelli', None),
         ('2023', 'Ma chi me lo fa fare?', 'HarperCollins', 106768),
         ('2025', 'Botanica della meraviglia', 'HarperCollins', 106419)]
LINGUE = L('Tradotti in cinese, spagnolo, coreano, portoghese, polacco, rumeno, francese, inglese e taiwanese.',
           'Translated into Chinese, Spanish, Korean, Portuguese, Polish, Romanian, French, English and Taiwanese.')
PARTNER = [
    'RAI, La7, Sky, RSI Svizzera, Radio24, Radio Capital, Radio Rock, France Culture, La Repubblica, Vanity Fair, linus, Donna Moderna, Elle, Harper’s Bazaar, Corriere della Sera, La Stampa, El País, La Vanguardia, Le Monde, Le Figaro',
    'IED, IULM, Sapienza, LUISS, San Raffaele, Politecnico di Milano, Columbia University, Università di Bologna, Federico II Napoli, Treccani Academy',
    'Generali, UniCredit, Intesa Sanpaolo, Reale Mutua, Ambrosetti/TEHA, Google, Amazon, Audible, Ferrero, Sanofi, Lamborghini, Ducati, Mercedes',
    'HarperCollins, Einaudi, Mondadori, Feltrinelli, Treccani, Rizzoli, Laterza, Solferino, Sperling & Kupfer, Zanichelli, Electa',
    'Salone del Libro Torino, Festival Gavoi, Pordenonelegge, Book Pride, Voices Firenze, WeWorld Festival, inQuiete, Repubblica delle Idee, Festival Filosofia Modena, Taobuk, Mare di Libri, Bookcity',
    'Auditorium Parco della Musica, Teatro Carcano, Triennale Milano, MAXXI, Galleria Nazionale, Villa Medici, Teatro Argentina, XNL Piacenza, Monk Roma, Circolo dei Lettori Torino, Fondazione Feltrinelli']


def insieme(l, img, alt, voci):
    return ('<section class="insieme">%s<div><h2 class="entra">%s</h2><nav aria-label="%s">%s</nav></div></section>' % (
        foto(img, alt), L('Facciamo qualcosa <b>insieme</b>', 'Let’s build something <b>together</b>')[l], L('Contatti', 'Contact')[l],
        ''.join('<a class="vai" href="%s">%s</a>' % v for v in voci)))


def progetto(l):
    voci_press = re.search(r'(\d+)</span> voci visibili|(\d+) voci', open(os.path.join(SITE, 'press.html')).read()); voci_press = voci_press.group(1) or voci_press.group(2)
    t = lambda d: d[l]
    o = ['''<section class="varco"><div class="varco-scena">%s<canvas aria-hidden="true"></canvas>
<h1><span class="uno">%s</span><span class="due">%s</span></h1></div></section>''' % (
        foto('piazza-palco', t(L('Dal palco, la piazza di Piacenza piena di persone durante il Festival del Pensare Contemporaneo', 'From the stage, the square in Piacenza full of people during the Festival del Pensare Contemporaneo')), extra=' fetchpriority="high"'),
        t(L('Un pianeta immaginario.', 'An imaginary planet.')), t(L('Che esiste.', 'That exists.')))]
    o.append('''<section class="origine"><blockquote><p>%s</p><footer>Jorge Luis Borges, <cite>Tlön, Uqbar, Orbis Tertius</cite>, %s</footer></blockquote>
<div class="coppia"><div class="svela" style="height:100%%">%s</div></div>
<h2 class="entra">%s</h2><div class="detto entra"><p>%s</p><p>%s</p><dl>%s</dl></div></section>''' % (
        t(L('«Tlön sarà un labirinto, ma è un labirinto ordito dagli uomini, un labirinto destinato a essere decifrato dagli uomini.»', '“Tlön may be a labyrinth, but it is a labyrinth plotted by men, a labyrinth destined to be deciphered by men.”')),
        t(L('Finzioni, 1944', 'Ficciones, 1944')), foto('coppia', 'Andrea Colamedici, Maura Gancitano', '(max-width: 900px) 100vw, 42vw'),
        t(L('Un progetto di <b>ricerca e divulgazione</b>', 'A project of <b>research and outreach</b>')),
        t(L('Tlon è un progetto di ricerca e divulgazione culturale e filosofica ideato da Maura Gancitano e Andrea Colamedici. Il nome deriva dal pianeta immaginario creato da Borges nel racconto contenuto in Finzioni: un mondo fittizio che, a forza di essere pensato, diventa reale.', 'Tlon is a cultural and philosophical research and outreach project conceived by Maura Gancitano and Andrea Colamedici. The name comes from the imaginary planet created by Borges in his story from Ficciones: a fictional (and dangerous) world that, by being thought into existence, becomes real.')),
        t(L('La missione è recuperare il modo originario di fare filosofia attraverso il dialogo e l’incontro umano, mescolando cultura alta e cultura pop, mettendo in connessione l’ambiente accademico con il mondo popolare.', 'Our mission is to recover the original way of doing philosophy through dialogue and human encounter, blending different registers, connecting research and public engagement.')),
        ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (t(a), t(b)) for a, b in ((L('Fondazione', 'Founded'), L('2015', '2015')), (L('Libreria', 'Bookstore'), L('Ottobre 2016', 'October 2016')), (L('Sede', 'Based in'), L('Roma', 'Rome'))))))
    ev = t(L('./eventi-festival.html', './eventi-festival-en.html'))
    o.append('<section class="viaggio notte"><div class="scena"><div class="rotaia"><div class="tappa apre"><h2>%s</h2><p>%s</p><p><a class="vai" href="%s">%s</a></p></div>%s</div></div></section>' % (
        t(L('Dove siamo <b>stati</b>', 'Where we have <b>been</b>')), t(L('Teatri, piazze, università, festival: i luoghi in cui il pensiero si fa con gli altri.', 'Theatres, squares, universities, festivals: the places where thinking happens with others.')), ev, t(L('Tutti gli eventi', 'All events')),
        ''.join('<figure class="tappa"><div class="foto">%s</div><h3>%s</h3><figcaption>%s</figcaption></figure>' % (foto(n, t(a), '(max-width: 900px) 90vw, 80vw'), t(c), e(t(d))) for n, c, d, a in TAPPE)))
    o.append('<div class="cose"><div class="testa"><h2 class="entra">%s</h2></div>' % t(L('Cinque modi di <b>fare filosofia</b>', 'Five ways of <b>doing philosophy</b>')))
    for c, n, ti, tx, u, v, a in COSE:
        f = FILM % (IMG, IMG, e(t(FILM_ALT))) if n == 'FILM' else ('<img src="./assets/images/libreria-3.jpeg" width="900" height="600" alt="%s" loading="lazy">' % e(t(a)) if n == 'libreria' else foto(n, t(a), '(max-width: 900px) 100vw, 50vw'))
        if n == 'FILM':
            f += '<button type="button" class="film-tasto" data-ferma="%s" data-avvia="%s">%s</button>' % (t(FERMA), t(AVVIA), t(FERMA))
        o.append('<section class="cosa" style="--c:%s"><div class="dice"><h3>%s</h3><div><p>%s</p><a class="vai" href="%s">%s</a></div></div><div class="foto">%s</div></section>' % (c, t(ti), t(tx), t(u), t(v), f))
    o.append('</div>')
    o.append('<section class="storia notte"><div class="testa"><h2 class="entra">%s</h2></div><ol>' % t(L('Una storia di <b>meraviglia</b>', 'A story of <b>wonder</b>')))
    for y, n, ti, tx in STORIA:
        im = '<img src="%s" alt="" loading="lazy">' % n if n and '/' in n else foto(n, '', '(max-width: 900px) 90vw, 25vw') if n else ''
        o.append('<li><div class="anno">%s</div><div class="entra"><h3>%s</h3><p>%s</p></div>%s</li>' % (y, t(ti), t(tx), im and '<div class="foto"><div class="svela">%s</div></div>' % im))
    o.append('</ol></section>')
    o.append('<section class="scaffale"><div class="testa"><h2 class="entra">%s</h2></div>%s<p class="lingue entra">%s</p></section>' % (
        t(L('I libri <b>insieme</b>', 'Books written <b>together</b>')),
        nastro(['<figure>%s<figcaption><b>%s</b>%s, %s</figcaption></figure>' % ('<img src="%s" alt="" loading="lazy">' % (N % i) if i else '<div class="solo" aria-hidden="true">%s</div>' % ti, ti, ed, y) for y, ti, ed, i in LIBRI]), t(LINGUE)))
    mg, ac = t(L('./maura-gancitano/', './maura-gancitano/en.html')), t(L('./andrea-colamedici/', './andrea-colamedici/en.html'))
    chi = lambda u, img, w, h, n, b, s: '<a class="chi" href="%s"><div class="ritratto"><img src="./assets/images/%s" width="%d" height="%d" alt="%s" loading="lazy"></div><div class="bio"><h3>%s</h3><p>%s</p><p>%s</p><span class="vai">%s</span></div></a>' % (u, img, w, h, n, n.replace(' ', '<br><b>') + '</b>', b, s, t(L('Scopri di più', 'Learn more')))
    o.append('<section class="noi"><div class="testa"><h2 class="entra">%s</h2></div><div class="due">%s%s</div><div class="squadra">%s</div></section>' % (
        t(L('Chi <b>siamo</b>', 'Who <b>we are</b>')),
        chi(mg, 'maura-gancitano.jpg', 1333, 2000, 'Maura Gancitano', t(L('Fondatrice. Filosofa, scrittrice, editrice, opinionista. Collabora con La Repubblica, Vanity Fair, linus, Donna Moderna.', 'Founder. Philosopher, writer, publisher, columnist. She contributes to La Repubblica, Vanity Fair, linus, Donna Moderna.')), t(L('Femminismo filosofico, educazione sentimentale, bellezza e corpo, letteratura. Autrice di «Specchio delle mie brame» ed «Erotica dei sentimenti» (Einaudi), «Animali narrativi» (Marsilio) e «La fabbrica della bellezza» (Rizzoli).', 'Pedagogy, emotional education, beauty and the body, literature. Author of “Specchio delle mie brame” and “Erotica dei sentimenti” (Einaudi), “Animali narrativi” (Marsilio) and “La fabbrica della bellezza” (Rizzoli).'))),
        chi(ac, 'andrea-colamedici.jpg', 2400, 1792, 'Andrea Colamedici', t(L('Fondatore. Filosofo, editore, formatore, regista, attore teatrale. Docente IED e IULM. Presidente di GenIA.', 'Founder. Philosopher, publisher, artist.')), t(L('IA e trasformazione digitale, leadership, Social Media Theory, educazione. Autore di «Ipnocrazia» (Tlon), «Prompt Thinking» (Polity) e «Arcipelago delle realtà» (UTET).', 'AI and digital transformation, Social Media Theory, cemetery studies. Author of “Ipnocrazia” (Tlon), “Prompt Thinking” (Polity) and “Arcipelago delle realtà” (UTET).'))),
        ''.join('<p><b>%s</b>%s</p>' % (n, t(r)) for n, r in (('Carlotta Di Mauro', L('Direttrice commerciale', 'Sales Director')), ('Chiara Battaglioni', L('Responsabile organizzazione', 'Head of Operations')), ('Federica Mazzata', L('Segreteria', 'Secretariat'))))))
    o.append('<section class="nomi"><div class="testa"><h2 class="entra">%s</h2></div>%s</section>' % (
        t(L('Hanno lavorato <b>con noi</b>', 'They have worked <b>with us</b>')), ''.join(nastro(['<span>%s</span>' % e(x) for x in r.split(', ')], -1 if i % 2 else 1) for i, r in enumerate(PARTNER))))
    o.append('<section class="dicono"><h2 class="entra">%s</h2><div class="entra"><p>%s</p><a class="vai" href="%s">%s</a></div></section>' % (
        t(L('Hanno scritto <b>di noi</b>', 'What has been written <b>about us</b>')), t(L('%s voci in otto lingue, dal 2017 a oggi: stampa, riviste accademiche, radio, televisione ed enciclopedie che hanno raccontato i libri, i concetti e i progetti nati qui.', '%s entries in eight languages, from 2017 to today: press, academic journals, radio, television and encyclopedias that have covered the books, concepts and projects born here.')) % voci_press,
        t(L('./press.html', './press-en.html')), t(L('Vai alla rassegna', 'See the coverage'))))
    o.append(insieme(l, 'ny-ombra', '', [(t(L('./formazione.html', './formazione-en.html')), t(L('Formazione', 'Education'))), (ev, t(L('Eventi', 'Events'))), (t(L('./contatti/', './contatti/en.html')), t(L('Contatti', 'Contact')))]))
    return '\n'.join(o)


# ------------------------------------------------------------------ Eventi

FERMA, AVVIA = L('Ferma', 'Pause'), L('Avvia', 'Play')
CAMPI = ['#8DB9F5', '#F5C400', '#2FD58A', '#C9A6FF', '#FF7A59']
VETRINA = [
    ('ted-lettere', L('Vienna', 'Vienna'), L('TEDAI Vienna, 28–30 ottobre 2026. Andrea alla Hofburg con «AI & Cognitive Sovereignty».', 'TEDAI Vienna, October 28–30, 2026. Andrea at the Hofburg with “AI & Cognitive Sovereignty”.'), '50% 70%'),
    ('santiago', L('Santiago', 'Santiago'), L('Congreso Futuro e II Cumbre de Filosofía, Cile, gennaio 2026.', 'Congreso Futuro and the 2nd Cumbre de Filosofía, Chile, January 2026.'), '30% 40%'),
    ('ny-sala', L('New York', 'New York'), L('The Botany of Wonder, Salotto, 26 febbraio 2026.', 'The Botany of Wonder, Salotto, February 26, 2026.'), '50% 50%'),
    ('cavalli', L('Piacenza', 'Piacenza'), L('Festival del Pensare Contemporaneo, con la direzione filosofica di Tlon.', 'Festival del Pensare Contemporaneo, under Tlon’s philosophical direction.'), '50% 50%'),
    ('ada-pubblico', L('Roma', 'Rome'), L('Tlon Fest, tre giorni di musica e pensiero a Villa Ada.', 'Tlon Fest, three days of music and thought at Villa Ada.'), '50% 50%'),
]
# data, luogo, titolo, testo, fotografie con alt (dal più recente; fonte assets/data/eventi.json)
ANNO = [
    (L('27–28 novembre', 'November 27–28'), L('Sibiu', 'Sibiu'), 'ICS Exchange Europe', L('Maura e Andrea presiedono la track Social Engagement and Communication.', 'Maura and Andrea chair the Social Engagement and Communication track.'), []),
    (L('25 novembre', 'November 25'), L('Torino', 'Turin'), 'INSIDE, Gallerie d’Italia', L('Lectio a due voci sull’Europa, con il Circolo dei lettori.', 'A lecture for two voices on Europe, with the Circolo dei lettori.'), []),
    (L('14 novembre', 'November 14'), L('Bienne', 'Biel/Bienne'), '13es Journées philosophiques', L('«Le courage de perdre la réalité», in francese.', '“Le courage de perdre la réalité”, in French.'), []),
    (L('28–30 ottobre', 'October 28–30'), L('Vienna', 'Vienna'), 'TEDAI Vienna', L('Andrea sul palco della conferenza TED europea sull’intelligenza artificiale. A margine, la conversazione con Geoffrey Hinton.', 'Andrea on the stage of Europe’s TED conference on artificial intelligence, and in conversation with Geoffrey Hinton.'),
     [('ted-palco', L('Andrea Colamedici sul palco di TEDAI Vienna', 'Andrea Colamedici on the TEDAI Vienna stage')), ('hinton', L('Geoffrey Hinton e Andrea Colamedici in conversazione', 'Geoffrey Hinton and Andrea Colamedici in conversation'))]),
    (L('10 ottobre', 'October 10'), L('Domus Aurea', 'Domus Aurea'), 'Moisai, Parco archeologico del Colosseo', L('«Architetture della meraviglia», lectio nella Sala Ottagona, a Roma.', '“Architetture della meraviglia”, a lecture in the Octagonal Room, in Rome.'), []),
    (L('24–27 settembre', 'September 24–27'), L('Piacenza', 'Piacenza'), 'Festival del Pensare Contemporaneo', L('«Attraversamenti», quarta edizione. Alla vigilia, la quinta edizione de Il Pod.', '“Attraversamenti”, the fourth edition. On the eve, the fifth edition of Il Pod.'), []),
    (L('28–30 agosto', 'August 28–30'), L('Alpbach', 'Alpbach'), 'European Forum Alpbach', L('Media & Activism Lab, con Nika Kovač.', 'Media & Activism Lab, with Nika Kovač.'), []),
    (L('2–5 luglio', 'July 2–5'), L('Gavoi', 'Gavoi'), 'L’Isola delle Storie', L('Il Festival letterario della Sardegna.', 'The literary festival of Sardinia.'), []),
    (L('1 luglio', 'July 1'), L('Salamanca', 'Salamanca'), 'Universidad Pontificia', L('«Pensar con prompts», una critica della ragione generativa.', '“Pensar con prompts”, a critique of generative reason.'), []),
    (L('22–26 giugno', 'June 22–26'), L('Pechino', 'Beijing'), 'Fangtang Forum, Tsinghua University', L('Andrea in giuria e tra i relatori; poi la presentazione delle edizioni cinesi con Chongqing Publishing House.', 'Andrea as juror and speaker; then the launch of the Chinese editions with Chongqing Publishing House.'), []),
    (L('28 maggio', 'May 28'), L('Bucarest', 'Bucharest'), 'Confindustria Romania', L('Il forum economico annuale.', 'The annual economic forum.'), []),
    (L('20 maggio', 'May 20'), L('Istanbul', 'Istanbul'), 'The Peripheral Constellation', L('Pensare dalla periferia, con Maura e Andrea.', 'Thinking from the periphery, with Maura and Andrea.'), []),
    (L('Aprile', 'April'), L('Barcellona', 'Barcelona'), 'Centre d’Arts Santa Mònica', L('La mostra collettiva «L’assalt de la il·lusió».', 'The collective exhibition “L’assalt de la il·lusió”.'), []),
    (L('23 marzo', 'March 23'), L('Milano', 'Milan'), 'Ipnocrazia, Teatro Carcano', L('Jianwei Xun intervistato dal vivo da Maura e Andrea, davanti a settecento persone.', 'Jianwei Xun interviewed live by Maura and Andrea, before an audience of seven hundred.'), []),
    (L('18 marzo', 'March 18'), L('Madrid', 'Madrid'), 'PARIX IA, Matadero', L('L’intelligenza artificiale e il futuro del pensiero. Lo stesso giorno, a Oslo, il panel su autoritarismo e ipnocrazia.', 'Artificial intelligence and the future of thought. On the same day, in Oslo, the panel on authoritarianism and hypnocracy.'), []),
    (L('4–6 marzo', 'March 4–6'), L('Mendoza', 'Mendoza'), 'Diálogos de Futuro', L('Lectio magistralis di Andrea alla Legislatura e conferenza alla Universidad Nacional de Cuyo.', 'Andrea’s keynote at the Legislatura and lecture at the Universidad Nacional de Cuyo.'), []),
    (L('26 febbraio', 'February 26'), L('New York', 'New York'), 'The Botany of Wonder', L('Coltivare lo stupore alla fine del mondo, al Salotto.', 'Cultivating awe at the end of the world, at Salotto.'),
     [('ny-palco', L('Andrea e Maura leggono al Salotto di New York', 'Andrea and Maura reading at Salotto, New York')), ('ny-pubblico', L('Il pubblico di New York', 'The New York audience'))]),
    (L('13–14 gennaio', 'January 13–14'), L('Santiago', 'Santiago'), 'Congreso Futuro', L('La II Cumbre de Filosofía, nel grande congresso cileno su scienza e pensiero.', 'The 2nd Cumbre de Filosofía, at Chile’s great congress on science and thought.'),
     [('cumbre', L('Il palco della II Cumbre de Filosofía', 'The stage of the 2nd Cumbre de Filosofía'))]),
]
GRANDI = [
    ('blu', L('Milano, Teatro Carcano', 'Milan, Teatro Carcano'), 'Lezioni di Meraviglia', L('Imparare a meravigliarsi, a non dare per scontato il mondo, ad esercitare l’erotica della complessità. Un ciclo di incontri in cui Andrea e Maura dialogano con musicisti, scienziati e artisti per affrontare ciò che sembra inaffrontabile: l’apparente mancanza di senso dell’esistenza.', 'Learning to wonder, to not take the world for granted, to exercise the erotic dimension of complexity. A series of encounters where Andrea and Maura dialogue with musicians, scientists and artists to address what seems unapproachable: the apparent meaninglessness of existence.'), L('Prima stagione nel 2021, oltre sette edizioni', 'First season in 2021, more than seven editions'), 'https://www.teatrocarcano.com/eventi/lezioni-meraviglia-tlon-murubutu-2223.htm', L('Andrea e Maura sul palco con due ospiti, luce blu', 'Andrea and Maura on stage with two guests, in blue light')),
    ('ada-palco', L('Roma, Villa Ada', 'Rome, Villa Ada'), L('Tlon Fest. Pensare la musica', 'Tlon Fest. Thinking Music'), L('Tre giorni di musica e pensiero. Filosofi, musicisti, artisti e intellettuali uniscono alto e basso, serio e faceto, passando da Mozart a Raffaella Carrà, dalla filosofia del Grunge a Franco Battiato, dalle boyband anni ’90 all’IA nella musica. Montagne russe dell’intelletto che si concludono con un party letterario.', 'Three days of music and thought. Philosophers, musicians, artists and intellectuals unite high and low, serious and playful, moving from Mozart to Raffaella Carrà, from the philosophy of Grunge to Franco Battiato, from ’90s boy bands to AI in music. An intellectual roller coaster concluding with a literary party.'), L('Tre giorni, ingresso libero', 'Three days, free entry'), None, L('Andrea e Maura aprono il Tlon Fest a Villa Ada', 'Andrea and Maura opening Tlon Fest at Villa Ada')),
    ('ada-party', L('Roma, Libreria Teatro Tlon', 'Rome, Libreria Teatro Tlon'), L('Party letterari', 'Literary parties'), L('Serate di celebrazione dell’amore per i libri, ispirate al fenomeno nato a New York e Amsterdam. Cellulari aboliti, luci soffuse, consigli personalizzati dalla nostra «farmacia letteraria». Un’oasi di cultura e socialità dove, tra una pagina e l’altra, nascono nuove amicizie accomunate dalla passione per la lettura.', 'Evenings celebrating the love of books, inspired by the phenomenon born in New York and Amsterdam. Cell phones banned, soft lighting, personalized recommendations from our “literary pharmacy”. An oasis of culture and sociality where, between pages, new friendships are born united by a passion for reading.'), L('Anche al Salone del Libro, con oltre 170 partecipanti', 'Also at the Turin Book Fair, with over 170 participants'), L('./librerie.html', './librerie-en.html'), L('Persone ai tavoli accanto al manifesto dei party letterari', 'People at tables beside the literary party manifesto')),
]
ALTRI = [
    (L('Putignano', 'Putignano'), 'Carnevale di Putignano', L('Andrea è il direttore filosofico del Carnevale più antico d’Europa. Ha scelto per le sfilate dei carri il tema della Sovversione nell’edizione 2024 e del Paradosso in quella del 2025. Un lavoro incentrato sul recupero delle radici filosofiche del Carnevale e sull’attualizzazione dei temi dei maestri cartapestai.', 'Andrea is the philosophical director of Europe’s oldest Carnival. He chose the theme of Subversion for the 2024 float parades and Paradox for 2025. A work focused on recovering the philosophical roots of Carnival and updating the themes of the papier-mâché masters.'), 'https://www.carnevalediputignano.it/'),
    (L('Parlamento Europeo', 'European Parliament'), 'Pensare Europeo', L('Un ciclo di incontri realizzato in collaborazione con il Parlamento Europeo, pensato per rafforzare il senso di appartenenza alla comunità europea mettendo in connessione eurodeputati con filosofi, attivisti, storici e artisti. Un ponte tra le istituzioni e i cittadini attraverso il dialogo culturale.', 'A series of encounters created in collaboration with the European Parliament, designed to strengthen the sense of belonging to the European community by connecting MEPs with philosophers, activists, historians and artists. A bridge between institutions and citizens through cultural dialogue.'), L('./podcast.html', './podcast-en.html')),
    (L('Triennale Milano, Monk Roma', 'Triennale Milano, Monk Rome'), 'Festa della Filosofia', L('Vivere la filosofia come facevano anche gli antichi: Socrate incontrava allievi e amici in forma conviviale, i libri di Platone sono conversazioni, Aristotele «passeggiava» con i discepoli. Esercizi ginnici e mentali, passeggiate filosofiche e conversazioni.', 'Living philosophy as the ancients did: Socrates met students and friends in convivial settings, Plato’s books are conversations, Aristotle “walked” with his disciples. Physical and mental exercises, philosophical walks and conversations.'), 'https://triennale.org/eventi/festa-della-filosofia'),
    (L('Streaming internazionale', 'International streaming'), 'Prendiamola con Filosofia', L('Dopo la prima edizione, che ha raggiunto due milioni di spettatori durante il lockdown, è tornata in una veste internazionale. Dalle 11 del mattino fino alle 23, una staffetta con grandi nomi del panorama culturale mondiale.', 'After the first edition, which reached two million viewers during lockdown, it returned in an international guise. From 11 am until 11 pm, a relay with big names from the global cultural scene.'), None),
    (L('Bari', 'Bari'), 'BariDiversa', L('Il Festival del Pensare Queer, organizzato per il Comune di Bari: un invito a riconoscere e onorare la diversità che abita la città e ciascuno di noi, facendo proprio l’insegnamento di Emily Dickinson: «Dì tutta la verità ma dilla obliqua».', 'The Festival of Queer Thinking, organized for the City of Bari: an invitation to recognize and honor the diversity that inhabits the city and each of us, embracing Emily Dickinson’s teaching: “Tell all the truth but tell it slant”.'), 'https://www.pugliaculture.it/rassegna/bari-diversa-festival-del-pensare-queer/'),
    (L('Roma, AANT', 'Rome, AANT'), 'GenIA Lab', L('Hub di ricerca transdisciplinare dell’Accademia delle Arti e Nuove Tecnologie, presieduto da Andrea. Un osservatorio permanente, aperto al dialogo con esperti esterni, che unisce la tradizione italiana dell’arte, della filosofia e della comunicazione con l’innovazione tecnologica.', 'Transdisciplinary research hub of the Accademia delle Arti e Nuove Tecnologie, chaired by Andrea. A permanent observatory, open to dialogue with external experts, uniting the Italian tradition of art, philosophy and communication with technological innovation.'), 'https://www.accademiadellearti.it/ricerca-e-produzione-artistica/genialab/'),
]
PENSATORI = 'Byung-Chul Han, Geoffrey Hinton, Eva Illouz, David Quammen, Alain de Botton, Vandana Shiva, Peter Singer, Telmo Pievani, Judith Butler, Roberto Saviano, Vito Mancuso, Emanuele Coccia, Nancy Fraser, Jean-Luc Nancy, Alessandro Baricco, Miguel Benasayag, Stefano Mancuso, Ilan Pappé, Roger-Pol Droit, Robert Darnton'
MUSICA = ['Vasco Brondi, Niccolò Fabi, Giovanni Truppi, Vinicio Capossela, Samuele Bersani, La Rappresentante di Lista, Jovanotti, Elisa, Brunori SAS', 'Giuliano Sangiorgi, Daniele Silvestri, Margherita Vicario, Colapesce e Dimartino, Willie Peyote, Rancore, Murubutu, Cristina Donà, Arisa, Dargen D’Amico', 'NAIP, Nayt, Francesco Bianconi, Emma Nolde, Eugenio in Via di Gioia, Dardust, Levante, Zen Circus, Tre Allegri Ragazzi Morti']
FESTIVAL = 'Salone del Libro, Festival di Gavoi, Pordenonelegge, Book Pride, Festival Filosofia, Voices, WeWorld Festival, inQuiete, Repubblica delle Idee, Bookcity, Torino Spiritualità, Taobuk'


def eventi(l):
    t = lambda d: d[l] if isinstance(d, dict) else d
    nomi = lambda s: ', '.join('<span>%s</span>' % e(x) for x in s.split(', '))
    rif = lambda u, x: '<a href="%s">%s</a>' % (t(u), x) if u else x
    o = ['<section class="vetrina" aria-label="%s"><h1>%s</h1>%s<div class="scelta">%s<button type="button" class="ferma" data-ferma="%s" data-avvia="%s">%s</button></div></section>' % (
        t(L('Dove siamo stati', 'Where we have been')), t(L('Dove siamo <b>stati</b>', 'Where we have <b>been</b>')),
        ''.join('<figure class="lastra" style="--c:%s"><div class="foto">%s</div><figcaption><span class="luogo">%s</span><span class="fatto">%s</span></figcaption></figure>' % (CAMPI[i], foto(n, '', '(max-width: 900px) 100vw, 63vw', extra=(' fetchpriority="high"' if i == 0 else ' loading="lazy"') + ' style="object-position:%s"' % pos), t(c), e(t(d))) for i, (n, c, d, pos) in enumerate(VETRINA)),
        ''.join('<button type="button" data-i="%d">%s</button>' % (i, t(v[1])) for i, v in enumerate(VETRINA)), t(FERMA), t(AVVIA), t(FERMA))]
    o.append('<section class="anno-qui"><div class="testa"><h2 class="entra">%s</h2></div><ol>' % t(L('Il <b>2026</b>, luogo per luogo', '<b>2026</b>, place by place')))
    for d, c, ti, tx, ff in ANNO:
        o.append('<li%s><div><h3>%s</h3><p><time>%s</time><b>%s</b>%s</p></div>' % (' class="grande"' if ff else '', t(c), t(d), e(ti), e(t(tx))))
        if len(ff) == 2:
            o.append('<div class="foto coppia2">%s</div>' % ''.join('<figure class="scorre">%s</figure>' % foto(n, t(a), '(max-width: 900px) 100vw, 50vw') for n, a in ff))
        elif ff:
            o.append('<div class="foto scorre">%s</div>' % foto(ff[0][0], t(ff[0][1])))
        o.append('</li>')
    o.append('</ol><p class="fine"><a class="vai" href="./news.html">%s</a></p></section>' % t(L('Tutta l’agenda, passata e futura', 'The full calendar, past and upcoming')))
    alb = [('piazza-pubblico', L('Piazza Cavalli', 'Piazza Cavalli')), ('municipale', L('Teatro Municipale', 'Teatro Municipale')), ('maura', L('Maura Gancitano', 'Maura Gancitano')), ('gotico', L('Palazzo Gotico', 'Palazzo Gotico')), ('piazza-sera', L('Piazza Cavalli, la sera', 'Piazza Cavalli, in the evening'))]
    figura = lambda n, a: '<figure>%s<figcaption>%s</figcaption></figure>' % (foto(n, '', '(max-width: 900px) 90vw, 60vw'), t(a))
    o.append('<section class="piacenza"><div class="film">%s<button type="button" data-ferma="%s" data-avvia="%s">%s</button></div><div class="dice"><h2 class="entra">Festival del Pensare <b>Contemporaneo</b></h2><div class="entra"><p>%s</p><p>%s</p><a class="vai" href="https://www.pensarecontemporaneo.it/">pensarecontemporaneo.it</a></div></div>%s</section>' % (
        FILM % (IMG, IMG, e(t(FILM_ALT))), t(FERMA), t(AVVIA), t(FERMA),
        t(L('Dal 2023 la città di Piacenza lavora all’ideazione e alla realizzazione di un Festival di caratura nazionale e richiamo internazionale con il quale, anno dopo anno, ispirare un futuro più consapevole di ciò che possiamo essere e realizzare insieme. Uno spazio, fisico e intellettuale, per stimolare il dialogo e la cooperazione tra personalità e pubblici diversi per età, interessi, storie e provenienze.', 'Since 2023, the city of Piacenza has been working on a Festival of national scope and international appeal with which, year after year, to inspire a future more aware of what we can be and achieve together. A space, both physical and intellectual, to stimulate dialogue and cooperation between personalities and audiences diverse in age, interests, histories and origins.')),
        t(L('Direzione filosofica di Tlon, curatela di Alessandro Fusacchia. Ventiquattromila presenze nel 2024, con il Presidente Mattarella.', 'Philosophical direction by Tlon, curation by Alessandro Fusacchia. Twenty-four thousand attendees in 2024, with President Mattarella.')),
        nastro([figura(*x) for x in alb], cls='nastro album')))
    o.append('<section class="formati"><div class="testa"><h2 class="entra">%s</h2><p>%s</p></div>' % (t(L('Eventi che <b>ideiamo e dirigiamo</b>', 'Events we <b>create and direct</b>')), t(L('Portiamo il pensiero nei luoghi dove può accadere qualcosa di imprevisto: teatri, piazze, festival, librerie. Ovunque si possa stare insieme a pensare.', 'We bring thought to places where something unexpected can happen: theaters, public squares, festivals, bookstores. Wherever people can gather to think together.'))))
    for n, dv, ti, tx, no, u, a in GRANDI:
        o.append('<section class="grande"><div class="foto"><div class="svela" style="height:100%%">%s</div></div><div class="dice entra"><p class="dove">%s</p>%s<p>%s</p><p class="nota">%s</p></div></section>' % (foto(n, t(a), '(max-width: 900px) 100vw, 66vw'), t(dv), rif(u, '<h3>%s</h3>' % t(ti)), t(tx), t(no)))
    o.append('<div class="altri">%s</div></section>' % ''.join('<div class="entra" style="--n:%d"><p class="dove">%s</p>%s<p>%s</p></div>' % (i % 2, t(dv), rif(u, '<h3>%s</h3>' % t(ti)), t(tx)) for i, (dv, ti, tx, u) in enumerate(ALTRI)))
    alb2 = [('arisa', L('Arisa, Piacenza 2024', 'Arisa, Piacenza 2024')), ('fabi', L('Niccolò Fabi, Piacenza 2023', 'Niccolò Fabi, Piacenza 2023')), ('dargen', L('Dargen D’Amico, Piacenza 2024', 'Dargen D’Amico, Piacenza 2024')), ('murubutu', L('Murubutu, Piacenza 2024', 'Murubutu, Piacenza 2024')), ('ada-ventaglio', L('Tlon Fest, Villa Ada', 'Tlon Fest, Villa Ada'))]
    o.append('<section class="nomi notte"><div class="testa"><h2 class="entra">%s</h2><p>%s</p></div>%s<div style="height:clamp(2.5rem,5vw,4.5rem)"></div>%s</section>' % (
        t(L('Concerti <b>filosofici</b>', 'Philosophical <b>concerts</b>')), t(L('Coltiviamo un dialogo perenne tra musica e filosofia attraverso eventi pubblici con musicisti e musiciste: concerti spettacolo, in particolare con La Rappresentante di Lista, dal titolo Lezioni di Meraviglia, talk, dialoghi e maratone in streaming.', 'We cultivate a perennial dialogue between music and philosophy through public events with musicians: concert-shows, especially with La Rappresentante di Lista, titled Lezioni di Meraviglia, talks, dialogues and streaming marathons.')),
        nastro([figura(*x) for x in alb2], cls='nastro album').replace('class="rotaia"', 'class="rotaia" style="font:inherit;letter-spacing:0;white-space:normal"'), ''.join(nastro(['<span>%s</span>' % e(x) for x in r.split(', ')], -1 if i % 2 else 1) for i, r in enumerate(MUSICA))))
    o.append('<section class="voci"><div class="quadro scorre">%s</div><p class="sotto">%s</p><div class="testa"><h2 class="entra">%s</h2><p>%s</p></div><p class="grandi">%s</p></section>' % (
        foto('hinton', t(TAPPE[4][3])), t(L('Andrea Colamedici con Geoffrey Hinton, Vienna, ottobre 2026', 'Andrea Colamedici with Geoffrey Hinton, Vienna, October 2026')), t(L('Dialoghi con grandi <b>pensatori</b>', 'Dialogues with great <b>thinkers</b>')),
        t(L('Coltiviamo un dialogo perenne con alcune tra le voci più importanti del pensiero contemporaneo mondiale: filosofi, scienziati, attivisti e intellettuali che stanno ridefinendo il modo in cui comprendiamo il presente e immaginiamo il futuro.', 'We cultivate a perennial dialogue with some of the most important voices in contemporary world thought: philosophers, scientists, activists and intellectuals who are redefining the way we understand the present and imagine the future.')), nomi(PENSATORI)))
    o.append('<section class="cosa" style="--c:#35C9BE;position:relative;top:0"><div class="dice"><h3>Il Pod</h3><div><p>%s</p><a class="vai" href="%s">%s</a></div></div><div class="foto"><img src="./assets/images/ilpod-teatro.jpg" width="1200" height="800" alt="%s" loading="lazy"></div></section>' % (
        t(L('Italian Podcast Awards: il premio per i podcast italiani, nato nel 2022 per celebrare un medium che sta trasformando il modo in cui ascoltiamo storie, idee e conversazioni. La quinta edizione si è tenuta a Piacenza nel settembre 2026.', 'Italian Podcast Awards: the award for Italian podcasts, created in 2022 to celebrate a medium that is transforming the way we listen to stories, ideas and conversations. The fifth edition took place in Piacenza in September 2026.')),
        t(L('./ilpod.html', './ilpod-en.html')), t(L('Scopri Il Pod', 'Discover Il Pod')), t(L('Il Pod al Teatro Municipale di Piacenza', 'Il Pod at the Teatro Municipale in Piacenza'))))
    o.append('<section class="voci"><div class="testa"><h2 class="entra">%s</h2><p>%s</p></div><p class="grandi">%s</p></section>' % (t(L('I festival dove <b>ci trovi</b>', 'Festivals where <b>you’ll find us</b>')), t(L('Oltre agli eventi che ideiamo e dirigiamo, Maura e Andrea partecipano regolarmente ai principali festival culturali italiani.', 'Besides the events we create and direct, Maura and Andrea regularly take part in Italy’s main cultural festivals.')), nomi(FESTIVAL)))
    o.append(insieme(l, 'piazza-palco', '', [('mailto:eventi@tlon.it', t(L('Scrivici per un evento', 'Write to us about an event'))), (t(L('./formazione.html', './formazione-en.html')), t(L('Formazione', 'Education')))]))
    return '\n'.join(o)


def scrivi(f, corpo, og, descr=None):
    p = os.path.join(SITE, f)
    s = open(p).read()
    testa, coda = s.split('<main', 1)[0], s.split('</main>', 1)[1]
    testa = re.sub(r'\s*<style>.*?</style>', '', testa, flags=re.S)
    testa = re.sub(r'<!-- (?:LOADER|CURSOR|CANVAS|MISSION PROGRESS)[^>]*-->\s*', '', testa)
    testa = re.sub(r'<div class="cursor[^>]*></div>\s*|<canvas id="canvas-bg"></canvas>\s*', '', testa)
    testa = re.sub(r'<div class="mission-progress" .*?</div>\s*</div>\s*', '', testa, flags=re.S)
    testa = re.sub(r'<body[^>]*>', '<body>', testa)
    testa = re.sub(r'(assets/images/)(?:og-tlon\.png|racconto/og-\w+\.jpg)', r'\1racconto/%s.jpg' % og, testa)
    if descr:
        testa = re.sub(r'((?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*', lambda m: m.group(1) + e(descr), testa)
    if 'racconto.css' not in testa:
        testa = testa.replace('</head>', '<link rel="stylesheet" href="/assets/css/racconto.css">\n<script>document.documentElement.classList.add(\'js\')</script>\n</head>')
    coda = re.sub(r'\s*<script(?![^>]*src=)[^>]*>.*?</script>', '', coda, flags=re.S)
    if 'racconto.js' not in coda:
        coda = coda.replace('</body>', '<script src="/assets/js/racconto.js" defer></script>\n</body>')
    open(p, 'w').write(testa + '<main id="contenuto" class="r">\n' + corpo + '\n</main>' + coda)
    print(f, len(corpo) // 1024, 'KB')


def pagine():
    for l, suf in (('it', ''), ('en', '-en')):
        scrivi('il-progetto%s.html' % suf, progetto(l), 'og-progetto', L('Tlon è un progetto di ricerca e divulgazione filosofica di Maura Gancitano e Andrea Colamedici: una scuola, una casa editrice, librerie, festival. Un pianeta immaginario che esiste.', 'Tlon is a philosophical research and outreach project by Maura Gancitano and Andrea Colamedici: a school, a publishing house, bookshops, festivals. An imaginary planet that exists.')[l])
        scrivi('eventi-festival%s.html' % suf, eventi(l), 'og-eventi')

# ------------------------------------------------------------------ home: il volo tra le fotografie, dopo l'apertura
# foto, nome, testo it/en/es, posizione nello spazio (frazioni di schermo) e taglio; l'ultima riempie lo schermo
VOLO = [
    ('ted-lettere', ('Vienna', 'Vienna', 'Viena'), ('TEDAI Vienna, 2026',) * 3, -.40, -.20),
    ('santiago', ('Santiago', 'Santiago', 'Santiago'), ('Congreso Futuro, 2026',) * 3, .47, .16),
    ('dargen', ('Dargen D’Amico',) * 3, ('Piacenza, 2024',) * 3, -.42, .42),
    ('ny-sala', ('New York', 'New York', 'Nueva York'), ('The Botany of Wonder, 2026',) * 3, .46, -.42),
    ('hinton', ('Geoffrey Hinton',) * 3, ('Vienna, 2026', 'Vienna, 2026', 'Viena, 2026'), -.44, -.42),
    ('ada-palco', ('Villa Ada',) * 3, ('Tlon Fest, Roma', 'Tlon Fest, Rome', 'Tlon Fest, Roma'), .46, .36),
    ('fabi-podcast', ('Niccolò Fabi',) * 3, ('Meno per Meno',) * 3, -.45, .08),
]
VOLO_FINE = (('Un mondo <em>intero</em>', 'A whole <em>world</em>', 'Un mundo <em>entero</em>'),
             ('Dove siamo stati', 'Where we have been', 'Dónde hemos estado'), ('Il progetto', 'The project', 'El proyecto'),
             ('Piazza Cavalli a Piacenza piena di pubblico, la sera', 'Piazza Cavalli in Piacenza full of people in the evening', 'La piazza Cavalli de Piacenza llena de público, al anochecer'))

def volo():
    for i, (f, suf) in enumerate((('index.html', ''), ('index-en.html', '-en'), ('index-es.html', '-en'))):
        fig = '\n'.join('<figure class="volo" data-x="%s" data-y="%s">%s<figcaption><b>%s</b>%s</figcaption></figure>' % (
            x, y, foto(n, '', '(max-width: 800px) 90vw, 60vw'), e(nome[i]), e(tx[i])) for n, nome, tx, x, y in VOLO)
        titolo, ev, pr, alt = (v[i] for v in VOLO_FINE)
        blocco = """<!-- volo:inizio -->
<section class="mondo" aria-labelledby="mondoTitolo"><div class="mondo-scena">
%s
<div class="mondo-fine">%s</div>
<div class="mondo-dice"><h2 id="mondoTitolo">%s</h2><p><a href="./eventi-festival%s.html">%s</a><a href="./il-progetto%s.html">%s</a></p></div>
</div></section>
<!-- volo:fine -->""" % (fig, foto('cavalli', alt), titolo, suf, ev, suf, pr)
        p = os.path.join(SITE, f); s = open(p).read()
        if '<!-- volo:inizio -->' in s:
            s = re.sub(r'<!-- volo:inizio -->.*?<!-- volo:fine -->', lambda m: blocco, s, flags=re.S)
        else:
            s = s.replace('    <!-- I LIBRI DI ANDREA E MAURA -->', blocco + '\n\n    <!-- I LIBRI DI ANDREA E MAURA -->', 1)
        assert blocco in s, f
        open(p, 'w').write(s); print(f, 'volo')


if __name__ == '__main__':
    pagine(); volo()
