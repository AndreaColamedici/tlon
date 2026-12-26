# -*- coding: utf-8 -*-
"""Formazione, in italiano e in inglese: la domanda fatta di sedie, i formati, i temi, con chi.

Testi e nomi nelle liste qui sotto. Le sedie sono in assets/js/aula.js (immagine ferma: assets/images/racconto/aula.webp),
lo stile in racconto.css. Uso: python3 tools/genera-formazione.py
"""
import html, importlib.util, os

QUI = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('racconto', os.path.join(QUI, 'genera-racconto.py')); R = importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
L, e, foto = R.L, html.escape, R.foto

FORMATI = [
    (L('Speech', 'Speech'), L('Interventi singoli per eventi, convention, kick‑off. Ispirazione e visione.', 'Single presentations for events, conventions, kick‑offs. Inspiration and vision.')),
    (L('Workshop', 'Workshop'), L('Sessioni interattive per piccoli gruppi. Pratica e confronto.', 'Interactive sessions for small groups. Practice and exchange.')),
    (L('Percorsi', 'Programs'), L('Programmi strutturati su più incontri. Trasformazione profonda.', 'Structured courses over multiple sessions. Deep transformation.')),
    (L('Docenza', 'Teaching'), L('Collaborazioni accademiche continuative. Corsi universitari, master, academy.', 'Ongoing academic collaborations. University courses, masters, academies.')),
]
# titolo, testo, fotografia, che cosa si vede
TEMI = [
    (L('AI e trasformazione digitale', 'AI and digital transformation'), L('Comprendere l’intelligenza artificiale oltre la tecnologia. Prompt thinking, etica dell’AI, impatto sociale e organizzativo. Da Ipnocrazia ai laboratori di innovazione.', 'Understanding artificial intelligence beyond technology. Prompt thinking, AI ethics, social and organizational impact. From Ipnocrazia to innovation labs.'), 'ted-palco', L('Andrea Colamedici sul palco del TEDAI Vienna', 'Andrea Colamedici on stage at TEDAI Vienna')),
    (L('Filosofia e pensiero critico', 'Philosophy and critical thinking'), L('Strumenti per navigare la complessità, porre le domande giuste, costruire visione. Dal metodo socratico alla filosofia contemporanea. Il cuore dell’identità Tlon.', 'Tools for navigating complexity, asking the right questions, building vision. From the Socratic method to contemporary philosophy. The heart of Tlon’s identity.'), 'cumbre', L('Il palco della II Cumbre de Filosofía, a Santiago del Cile', 'The stage of the 2nd Cumbre de Filosofía in Santiago, Chile')),
    (L('Educazione e formazione', 'Education and training'), L('Pedagogia, didattica, formazione dei formatori. Come si trasmette il sapere, come si costruisce pensiero critico nelle nuove generazioni.', 'Pedagogy, teaching methods, training trainers. How knowledge is transmitted, how critical thinking is built in new generations.'), 'ny-pubblico', L('Il pubblico in ascolto al Salotto di New York', 'The audience listening at Salotto in New York')),
    (L('Diversity & Inclusion', 'Diversity & Inclusion'), L('Percorsi su genere, inclusione, linguaggio. Una formazione che parte dalla filosofia per arrivare alla pratica quotidiana.', 'Programs on gender, inclusion, language. Training that starts from philosophy to arrive at daily practice.'), 'maura', L('Maura Gancitano al microfono', 'Maura Gancitano at the microphone')),
    (L('Senso del lavoro', 'Meaning of work'), L('Perché lavoriamo? Come lavoriamo? Percorsi per ripensare cultura aziendale, motivazione, purpose. Dal libro «Ma chi me lo fa fare?» alla pratica quotidiana.', 'Why do we work? How do we work? Programs to rethink company culture, motivation, purpose. From the book “Ma chi me lo fa fare?” to daily practice.'), 'intervento', L('Andrea Colamedici durante un intervento', 'Andrea Colamedici giving a talk')),
    (L('Comunicazione e media', 'Communication and media'), L('Narrazione, social media, divulgazione. Come raccontare idee complesse in modo accessibile senza banalizzarle.', 'Storytelling, social media, knowledge sharing. How to communicate complex ideas in accessible ways without trivializing them.'), 'fabi-podcast', L('Maura Gancitano, Andrea Colamedici e Niccolò Fabi registrano un podcast', 'Maura Gancitano, Andrea Colamedici and Niccolò Fabi recording a podcast')),
]
CHI = [
    (L('Aziende e consulenza', 'Corporate and consulting'), L(*['Ambrosetti/TEHA, Google, Amazon / Audible, Ferrero, Sanofi, WINDTRE, Veralab, Lamborghini, Ducati, Mercedes, Bloom, Angelini, Clivet, Dassault, eFM, Atlantis Company, National Geographic, Depro'] * 2)),
    (L('Istituzioni e terzo settore', 'Institutions and third sector'), L('Camera dei Deputati, Parlamento Europeo, Save the Children, Oxfam, UNHCR, WeWorld, Valore D, CGIL, CISL, Legacoop, CNA, Confindustria, AVIS, Fondazione Cassa di Risparmio di Cuneo, Consorzio Dafne, Unione Nazionale Consumatori, Cresco', 'Italian Parliament, European Parliament, Save the Children, Oxfam, UNHCR, WeWorld, Valore D, CGIL, CISL, Legacoop, CNA, Confindustria, AVIS, Fondazione Cassa di Risparmio di Cuneo, Consorzio Dafne, National Consumer Union, Cresco')),
    (L('Banche e assicurazioni', 'Banks and insurance'), L(*['Generali, UniCredit, Intesa Sanpaolo, Reale Mutua, BPER, BNL, BNP Paribas, Findomestic, Banca Etica'] * 2)),
    (L('Formazione e scuole', 'Education and schools'), L('Learning Institute, IMUN, AFAM, Treccani Academy, Complexity Institute, Associazione Pedagogica Italiana, Società Italiana Ricerca Didattica', 'Learning Institute, IMUN, AFAM, Treccani Academy, Complexity Institute, Italian Pedagogical Association, Italian Society for Didactic Research')),
]
ATENEI = L(['IED, Istituto Europeo di Design; IULM Milano; Sapienza Università di Roma; Università Vita-Salute San Raffaele; LUISS; Politecnico di Milano; Politecnico di Torino; Università Cattolica; Bicocca', 'Roma Tre; Università di Bologna; Università di Torino; Federico II Napoli; Università di Verona; Università di Trento; Università di Perugia; Università di Foggia', 'Università di Udine; Università di Messina; Università dell’Aquila; Università di Bari; Consorzio UNO, Oristano; Universidad Nacional de Cuyo, Mendoza; Universidad del Sur de Buenos Aires; Master Giornalismo Bologna; Treccani Academy'],
           ['IED, European Institute of Design; IULM Milan; Sapienza University of Rome; Vita-Salute San Raffaele University; LUISS; Politecnico di Milano; Politecnico di Torino; Università Cattolica; Bicocca', 'Roma Tre; University of Bologna; University of Turin; Federico II Naples; University of Verona; University of Trento; University of Perugia; University of Foggia', 'University of Udine; University of Messina; University of L’Aquila; University of Bari; Consorzio UNO, Oristano; Universidad Nacional de Cuyo, Mendoza; Universidad del Sur de Buenos Aires; Master in Journalism Bologna; Treccani Academy'])


def nomi(r, sep, i):
    return R.nastro(['<span>%s</span>' % e(x) for x in r.split(sep)], -1 if i % 2 else 1)


def pagina(l):
    t = lambda d: d[l]
    dice = ['<div class="aula-dice"><h1>%s</h1><p>%s</p></div>' % (t(L('La filosofia come <b>strumento</b>', 'Philosophy as a <b>tool</b>')), t(L('Percorsi per aziende, istituzioni e università che trasformano il pensiero critico in competenza organizzativa. Per chi vuole andare oltre le soluzioni preconfezionate, costruendo le proprie domande. E le proprie risposte.', 'Programs for companies, institutions and universities that transform critical thinking into organizational competence. For those who want to go beyond prepackaged solutions, constructing their own questions. And their own answers.')))]
    dice.append('<noscript><img class="aula-ferma" src="./assets/images/racconto/aula.webp" alt="" width="620" height="890"></noscript><canvas aria-hidden="true"></canvas>')
    dice += ['<div class="aula-dice"><h2>%s</h2><p>%s</p></div>' % (t(a), t(b)) for a, b in FORMATI]
    o = ['<section class="aula"><div class="aula-scena">%s</div></section>' % ''.join(dice)]
    o.append('<section class="soglia"><p class="accende">%s</p><div class="entra"><p>%s</p><p style="margin-top:1em">%s</p></div></section>' % (
        t(L('La filosofia è la chiave per salvare il meglio del sapere che abbiamo alle spalle e portare alla luce limiti e slanci del futuro che già ci circonda.', 'Philosophy is the key to preserving the best of the knowledge behind us and bringing to light the limits and aspirations of the future that already surrounds us.')),
        t(L('La formazione Tlon nasce dall’idea che la filosofia sia uno strumento concreto per orientarsi nella complessità. Lavoriamo con aziende, istituzioni e università per costruire percorsi su misura che affrontano le grandi questioni del nostro tempo: il senso del lavoro, la trasformazione digitale, la leadership consapevole, l’inclusione.', 'Tlon’s training approach is built on the idea that philosophy is a concrete tool for navigating complexity. We work with companies, institutions, and universities to build customized programs that address the great questions of our time: the meaning of work, digital transformation, conscious leadership, inclusion.')),
        t(L('Sviluppiamo metodi per costruire le proprie domande. Il nostro approccio mescola registri diversi, creando esperienze formative che restano.', 'We develop methods for constructing one’s own questions. Our approach mixes different registers, creating educational experiences that last.'))))
    o.append('<section class="temi"><div class="testa"><h2 class="entra">%s</h2><p>%s</p></div><div class="lastre">%s</div></section>' % (
        t(L('I temi che <b>affrontiamo</b>', 'Topics we <b>address</b>')), t(L('Ogni percorso è costruito su misura, ma questi sono i territori che esploriamo più spesso.', 'Each program is custom-built, but these are the territories we most often explore.')),
        ''.join('<article class="tema">%s<div><h3><button type="button">%s</button></h3><p>%s</p></div></article>' % (foto(f, t(alt), '(max-width: 900px) 100vw, 60vw'), e(t(a)), t(b)) for a, b, f, alt in TEMI)))
    o.append('<section class="nomi conchi"><div class="testa"><h2 class="entra">%s</h2></div>%s</section>' % (
        t(L('Chi ha scelto <b>Tlon</b>', 'Who has chosen <b>Tlon</b>')), ''.join('<h3>%s</h3>%s' % (t(a), nomi(t(b), ', ', i)) for i, (a, b) in enumerate(CHI))))
    o.append('<section class="nomi insegna"><div class="testa"><h2 class="entra">%s</h2><p>%s</p></div>%s</section>' % (
        t(L('Il mondo <b>accademico</b>', 'The <b>academic</b> world')), t(L('Abbiamo collaborato con o tenuto lezioni e incontri presso:', 'We have collaborated with or given lectures at:')), ''.join(nomi(r, '; ', i) for i, r in enumerate(t(ATENEI)))))
    o.append('<section class="insieme">%s<div><h2 class="entra">%s</h2><p>%s</p><nav aria-label="%s"><a class="vai" href="mailto:eventi@tlon.it">eventi@tlon.it</a><a class="vai" href="%s">%s</a><a class="vai" href="%s">%s</a></nav></div></section>' % (
        foto('carcano', t(L('La platea piena del Teatro Carcano di Milano', 'The full house at Teatro Carcano in Milan'))), t(L('Costruiamo qualcosa <b>insieme</b>', 'Let’s build something <b>together</b>')), t(L('Raccontaci il tuo progetto.', 'Tell us about your project.')), t(L('Contatti', 'Contact')),
        t(L('./il-progetto.html', './il-progetto-en.html')), t(L('Scopri Tlon', 'Discover Tlon')), t(L('./contatti/', './contatti/en.html')), t(L('Contatti', 'Contact'))))
    return '\n'.join(o)


for l, f in (('it', 'formazione.html'), ('en', 'formazione-en.html')):
    R.scrivi(f, pagina(l), 'og-progetto')
    p = os.path.join(R.SITE, f); s = open(p).read()
    if 'aula.js' not in s: s = s.replace('<script src="/assets/js/racconto.js" defer></script>', '<script src="/assets/js/racconto.js" defer></script>\n<script src="/assets/js/aula.js" defer></script>')
    open(p, 'w').write(s)
