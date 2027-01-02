#!/usr/bin/env python3
"""Genera antartide/index.html (italiano) e antartide/es/index.html (spagnolo).

Uso: python3 tools/antartide/genera.py
La carta polare (coste Natural Earth, pubblico dominio) sta in polo.frag.

Tre stati della pagina, da cambiare qui sotto:
  before  annuncio, righe delle firme bianche
  signed  dopo la firma: riempire FIRMATARI con i nomi veri, in ordine di firma
  review  dal gennaio 2028: rendiconto
"""
import html
from pathlib import Path

STATO = "before"
FIRMATARI = []  # solo nomi reali, dopo la firma

QUI = Path(__file__).parent
RADICE = QUI.parent.parent / "antartide"
POLO = (QUI / "polo.frag").read_text(encoding="utf-8")
SA, PA, FR = (447.5, 50.7), (464.5, 207.4), (519.5, 278.5)
ROM = ["I", "II", "III", "IV", "V", "VI", "VII"]
e = html.escape

FONTI = [
    ("Malwarebytes", "https://www.malwarebytes.com/blog/news/2025/06/openai-forced-to-preserve-chatgpt-chats"),
    ("404 Media", "https://www.404media.co/researchers-secretly-ran-a-massive-unauthorized-ai-persuasion-experiment-on-reddit-users/"),
    ("TechCrunch", "https://techcrunch.com/2025/05/15/xai-blames-groks-obsession-with-white-genocide-on-an-unauthorized-modification"),
    ("OpenAI", "https://openai.com/index/expanding-on-sycophancy/"),
    ("AI Act, art. 5", "https://artificialintelligenceact.eu/article/5/"),
    ("Bloomberg Law", "https://news.bloomberglaw.com/us-law-week/judge-blesses-1-5-billion-anthropic-copyright-deal-with-authors"),
    ("The Lancet Gastroenterology & Hepatology", "https://wrap.warwick.ac.uk/id/eprint/191005"),
]

T = {
"it": dict(
    lang="it", altra="es", altra_nome="Español", altra_href="./es/", base="./", su="../",
    title="Dichiarazione antartica sulla sovranità cognitiva | Tlon",
    desc="Sette principi per proteggere la mente negli strumenti con cui pensa. Una dichiarazione di Andrea Colamedici e Maura Gancitano, da firmare in Antartide nel gennaio 2027.",
    og="Sette principi per proteggere la mente negli strumenti con cui pensa. Da Roma alla base Frei, gennaio 2027.",
    h1="Dichiarazione antartica sulla sovranità cognitiva",
    salta="Vai al testo della dichiarazione", nav_aria="Sezioni della pagina",
    nav=("La rotta", "Il testo", "Dopo la firma"),
    lead="Sette principi per proteggere la mente negli strumenti con cui pensa.",
    cta="Leggi la dichiarazione", cta2="Segui la rotta da Roma",
    map_aria="Carta dell’emisfero australe in proiezione polare: l’Antartide al centro, la base Frei segnata in arancio",
    r_h2="Le macchine sono entrate nel pensiero prima delle regole",
    r_aria="Roma, 41 gradi e 54 primi nord", r_small="Roma, da dove parte questa pagina",
    r_p="Tre fatti, che chiunque usi un sistema generativo può verificare, reggono tutto quello che segue.",
    fatti=("Sono entrati nel modo in cui le persone leggono, scrivono, ricordano e decidono.",
           "Sono stati addestrati sulle parole e sulle opere di miliardi di esseri umani.",
           "Pochi soggetti li governano, e possono modificarli senza informare chi li usa."),
    s_h2="A Santiago il primo passo è già nella Costituzione",
    s_aria="Santiago del Cile, 33 gradi e 27 primi sud", s_small="Santiago, 11.910 km da Roma in linea d’aria",
    s_p=("Il 25 ottobre 2021 il Cile ha protetto per primo l’attività cerebrale nella propria Costituzione. I sistemi generativi agiscono sul linguaggio, sulla memoria e sul giudizio senza toccare il cervello.",
         "La dichiarazione chiede il passo successivo. Dall’11 al 16 gennaio 2027 Santiago ospita Congreso Futuro, dove Andrea Colamedici e Maura Gancitano parlano il 12."),
    s_cap="Costituzione del Cile, articolo 19 numero 1, nel testo introdotto dalla legge 21.383, pubblicata nel Diario Oficial il 25 ottobre 2021.",
    m_h2="Poi il mare, e una linea tracciata nel 1959",
    c_aria="Carta della rotta da Santiago a Punta Arenas e alla base Frei, con il sessantesimo parallelo sud",
    c_cap="Proiezione polare, il Polo Sud al centro. Coste da Natural Earth.",
    st=(("Da Punta Arenas decide il meteo", ["Dopo il congresso i relatori scendono a Punta Arenas, 2.192 km più a sud. Il volo per l’isola Re Giorgio parte quando il cielo sullo stretto di Drake lo permette."]),
        ("A sud di questa linea vale un Trattato", ["Il 1º dicembre 1959, a Washington, dodici Stati, fra cui il Cile, stabilirono che l’Antartide sarebbe stata usata solo a fini pacifici e vi garantirono la libertà della ricerca, senza che nessuno rinunciasse ai propri diritti di sovranità territoriale.", "Nel 1991 il Protocollo di Madrid la designò riserva naturale, consacrata alla pace e alla scienza."]),
        ("Base Presidente Eduardo Frei Montalva", ["Isola Re Giorgio, Shetland Meridionali, 1.227 km oltre Punta Arenas. Qui la dichiarazione arriva perché i relatori della spedizione possano firmarla."])),
    foto_alt="Case basse rosse, blu e gialle lungo una baia grigia, colline scure con chiazze di neve",
    foto_cap="Villa Las Estrellas, il villaggio cileno accanto alla base Frei, in un giorno di gennaio. Fotografia di SnowSwan, 22 gennaio 2011, licenza CC BY-SA 3.0, da Wikimedia Commons.",
    t_h2="Il testo che arriva alla base", lang_aria="Lingua del testo",
    fonte="Fonte",
    w_h2="Prima della dichiarazione, un paper in quattro livelli",
    w_p="Nel 2026 Andrea Colamedici e Maura Gancitano hanno depositato su SSRN «Cognitive Sovereignty: A Four-Level Disambiguation for AI Policy». La parola «IA» copre quattro cose diverse, e a ciascuna spetta un verbo politico.",
    livelli=(("Epistemico", "La ricerca scientifica. Il verbo è sottrarre: liberarla dalla dipendenza da chi la finanzia."),
             ("Tecnico-capacitativo", "L’infrastruttura di calcolo. Il verbo è creare: capacità pubblica per la ricerca, la sanità, la scuola."),
             ("Industriale-produttivo", "I prodotti commerciali. Il verbo è disciplinare: trasparenza, responsabilità, divieto di pratiche manipolative."),
             ("Politico-proprietario", "La struttura proprietaria che li controlla. Il verbo è disarticolare la concentrazione, lavorando sugli altri tre livelli.")),
    w_cta="Leggi il paper su SSRN",
    w_audit="Dallo stesso lavoro nasce la Cognitive Sovereignty Audit, una procedura con cui chi usa un sistema ospitato misura da sé che cosa può verificare e che cosa può possedere di ciò che elabora il suo pensiero. La prima versione è del giugno 2026.",
    d_h2="Dopo la firma, un anno per vedere che cosa ne è stato",
    fasi=(("Gennaio 2027", "La firma alla base Frei. Se il meteo chiude il volo, a Punta Arenas."),
          ("Dal giorno dopo", "Il testo va nei paesi e nelle discipline di chi l’ha firmato, e si apre alle adesioni."),
          ("Gennaio 2028", "I firmatari rendono conto in pubblico dell’atto che hanno scritto accanto alla firma, e dicono anche che cosa non sono riusciti a fare.")),
    bozza="Questa è una bozza. Prima della firma i relatori della spedizione possono emendarla, e la versione che conta sarà quella firmata.",
    pdf_file="dichiarazione-antartica-bozza.pdf", pdf="Scarica la bozza", lettera_p="La firma sarà raccontata nella TlonLetter.", lettera="Iscriviti alla TlonLetter",
    firmata="Firmata alla base Frei da",
    piede="La dichiarazione è stata scritta a Roma da Andrea Colamedici e Maura Gancitano, filosofi e fondatori di Tlon. Il diritto alla sorpresa viene da «Arcipelago delle realtà» (UTET, 2026); la definizione di sovranità cognitiva dal libro a cui stanno lavorando.",
    crediti="Le distanze sono calcolate in linea d’aria. Le coste della carta vengono da Natural Earth, di pubblico dominio. La fotografia di Villa Las Estrellas è di SnowSwan (Wikimedia Commons, CC BY-SA 3.0). I caratteri sono Bodoni Moda e Libre Baskerville.",
    contatti="Contatti",
),
"es": dict(
    lang="es", altra="it", altra_nome="Italiano", altra_href="../", base="../", su="../../",
    title="Declaración Antártica sobre la soberanía cognitiva | Tlon",
    desc="Siete principios para proteger la mente en las herramientas con las que piensa. Una declaración de Andrea Colamedici y Maura Gancitano, para firmar en la Antártica en enero de 2027.",
    og="Siete principios para proteger la mente en las herramientas con las que piensa. De Roma a la base Frei, enero de 2027.",
    h1="Declaración Antártica sobre la soberanía cognitiva",
    salta="Ir al texto de la declaración", nav_aria="Secciones de la página",
    nav=("La ruta", "El texto", "Después de la firma"),
    lead="Siete principios para proteger la mente en las herramientas con las que piensa.",
    cta="Leer la declaración", cta2="Seguir la ruta desde Roma",
    map_aria="Carta del hemisferio sur en proyección polar: la Antártica en el centro, la base Frei marcada en naranja",
    r_h2="Las máquinas entraron en el pensamiento antes que las reglas",
    r_aria="Roma, 41 grados y 54 minutos norte", r_small="Roma, de donde parte esta página",
    r_p="Tres hechos, que cualquiera que use un sistema generativo puede comprobar, sostienen todo lo que sigue.",
    fatti=("Han entrado en la manera en que las personas leen, escriben, recuerdan y deciden.",
           "Fueron entrenados con las palabras y las obras de miles de millones de seres humanos.",
           "Unos pocos actores los gobiernan, y pueden modificarlos sin informar a quienes los usan."),
    s_h2="En Santiago el primer paso ya está en la Constitución",
    s_aria="Santiago de Chile, 33 grados y 27 minutos sur", s_small="Santiago, a 11.910 km de Roma en línea recta",
    s_p=("El 25 de octubre de 2021 Chile fue el primer país en proteger la actividad cerebral en su Constitución. Los sistemas generativos actúan sobre el lenguaje, la memoria y el juicio sin tocar el cerebro.",
         "La declaración pide el paso siguiente. Del 11 al 16 de enero de 2027 Santiago acoge Congreso Futuro, donde Andrea Colamedici y Maura Gancitano hablan el día 12."),
    s_cap="Constitución Política de Chile, artículo 19 número 1, en el texto introducido por la Ley 21.383, publicada en el Diario Oficial el 25 de octubre de 2021.",
    m_h2="Después el mar, y una línea trazada en 1959",
    c_aria="Carta de la ruta de Santiago a Punta Arenas y a la base Frei, con el paralelo 60 sur",
    c_cap="Proyección polar, el Polo Sur en el centro. Costas de Natural Earth.",
    st=(("Desde Punta Arenas decide el clima", ["Después del congreso los expositores bajan a Punta Arenas, 2.192 km más al sur. El vuelo a la isla Rey Jorge sale cuando el cielo sobre el paso Drake lo permite."]),
        ("Al sur de esta línea rige un Tratado", ["El 1 de diciembre de 1959, en Washington, doce Estados, entre ellos Chile, acordaron que la Antártica se utilizaría solo para fines pacíficos y garantizaron en ella la libertad de investigación, sin que ninguno renunciara a sus derechos de soberanía territorial.", "En 1991 el Protocolo de Madrid la designó reserva natural, consagrada a la paz y a la ciencia."]),
        ("Base Presidente Eduardo Frei Montalva", ["Isla Rey Jorge, Shetland del Sur, 1.227 km más allá de Punta Arenas. Aquí llega la declaración para que los expositores de la expedición puedan firmarla."])),
    foto_alt="Casas bajas rojas, azules y amarillas a lo largo de una bahía gris, cerros oscuros con manchas de nieve",
    foto_cap="Villa Las Estrellas, el poblado chileno junto a la base Frei, un día de enero. Fotografía de SnowSwan, 22 de enero de 2011, licencia CC BY-SA 3.0, de Wikimedia Commons.",
    t_h2="El texto que llega a la base", lang_aria="Idioma del texto",
    fonte="Fuente",
    w_h2="Antes de la declaración, un artículo en cuatro niveles",
    w_p="En 2026 Andrea Colamedici y Maura Gancitano depositaron en SSRN «Cognitive Sovereignty: A Four-Level Disambiguation for AI Policy». La palabra «IA» cubre cuatro cosas distintas, y a cada una le corresponde un verbo político.",
    livelli=(("Epistémico", "La investigación científica. El verbo es sustraer: liberarla de la dependencia de quien la financia."),
             ("Técnico-capacitativo", "La infraestructura de cómputo. El verbo es crear: capacidad pública para la investigación, la salud, la escuela."),
             ("Industrial-productivo", "Los productos comerciales. El verbo es disciplinar: transparencia, responsabilidad, prohibición de prácticas manipuladoras."),
             ("Político-propietario", "La estructura de propiedad que los controla. El verbo es desarticular la concentración, trabajando sobre los otros tres niveles.")),
    w_cta="Leer el artículo en SSRN",
    w_audit="Del mismo trabajo nace la Cognitive Sovereignty Audit, un procedimiento con el que quien usa un sistema alojado mide por sí mismo qué puede verificar y qué puede poseer de aquello que procesa su pensamiento. La primera versión es de junio de 2026.",
    d_h2="Después de la firma, un año para ver qué ha sido de ella",
    fasi=(("Enero de 2027", "La firma en la base Frei. Si el clima cierra el vuelo, en Punta Arenas."),
          ("Desde el día siguiente", "El texto va a los países y a las disciplinas de quienes lo firmaron, y se abre a las adhesiones."),
          ("Enero de 2028", "Los firmantes rinden cuentas en público del acto que escribieron junto a su firma, y dicen también lo que no lograron hacer.")),
    bozza="Este es un borrador. Antes de la firma los expositores de la expedición pueden enmendarlo, y la versión que cuenta será la firmada.",
    pdf_file="declaracion-antartica-borrador.pdf", pdf="Descargar el borrador", lettera_p="La firma se contará en la TlonLetter, el boletín de Tlon en italiano.", lettera="Suscribirse a la TlonLetter",
    firmata="Firmada en la base Frei por",
    piede="La declaración fue escrita en Roma por Andrea Colamedici y Maura Gancitano, filósofos y fundadores de Tlon. El derecho a la sorpresa viene de «Arcipelago delle realtà» (UTET, 2026); la definición de soberanía cognitiva, del libro en el que están trabajando.",
    crediti="Las distancias están calculadas en línea recta. Las costas de la carta provienen de Natural Earth, de dominio público. La fotografía de Villa Las Estrellas es de SnowSwan (Wikimedia Commons, CC BY-SA 3.0). Las tipografías son Bodoni Moda y Libre Baskerville.",
    contatti="Contacto",
),
}

D = {
"it": dict(
    inc="Noi che firmiamo, riuniti in Antartide nel gennaio 2027 su invito di Congreso Futuro, dichiariamo che la mente di ogni persona va protetta anche negli strumenti con cui pensa.",
    prem=["Ricordiamo che nel 1959, in piena guerra fredda, dodici Stati, fra cui il Cile, stabilirono che l’Antartide sarebbe stata usata esclusivamente a fini pacifici e vi garantirono la libertà della ricerca, senza che nessuno rinunciasse ai propri diritti di sovranità territoriale. Alcuni di loro erano avversari, e seppero darsi una regola in tempo.",
          "Ricordiamo che nel 2021 il Cile ha riformato la propria Costituzione perché la legge protegga in modo speciale l’attività cerebrale e le informazioni che ne provengono.",
          "Constatiamo che una parte crescente del ricordare, dello scrivere e del decidere avviene ormai insieme a sistemi generativi. Ampliano l’accesso al sapere e accelerano la ricerca. I più usati sono nelle mani di pochi, che possono modificarli senza informare chi se ne serve.",
          "Nessuno possiede la lingua in cui abbiamo imparato a pensare. Questi sistemi, che cominciano anch’essi a formarci, hanno un proprietario, e la sua benevolenza non basta a renderci liberi.",
          "Affermiamo che il valore di una persona non dipende da ciò che sa fare meglio di una macchina, e che la sua mente va protetta anche là dove la macchina fa meglio."],
    d="Ciò che non ha nome non può essere protetto. Chiamiamo sovranità cognitiva la capacità, per una persona e per una comunità, di conoscere le condizioni in cui pensa e di poterle cambiare. La perde chi, nel pensare, è soggetto a un potere che non può vedere né contestare.",
    en="Per garantirla enunciamo sette principi.",
    pr=[("Gli strumenti del pensiero", "Ciò che una persona affida a un sistema per pensare, a cominciare dalle sue conversazioni e dai suoi ricordi, gode della stessa tutela delle informazioni che provengono dal suo cervello. Appartiene a lei, che deve poterlo vedere, portare altrove e cancellare.",
         "Nel maggio 2025 un tribunale federale di New York ha ordinato a OpenAI di conservare anche le conversazioni che gli utenti di ChatGPT avevano cancellato. L’ordine è rimasto in vigore fino a ottobre."),
        ("Il limite del consenso", "Il consenso non autorizza a manipolare. Le tecniche che piegano il giudizio di una persona a sua insaputa, o approfittando di una sua fragilità, restano illecite anche quando ha accettato le condizioni d’uso. Per l’infanzia la tutela è più severa.",
         "Nel 2025 si è saputo che ricercatori dell’Università di Zurigo avevano pubblicato su un forum di Reddit più di 1.700 commenti scritti da un’IA, per misurare quanto spostassero le opinioni. Nessun utente era stato avvertito."),
        ("Il diritto di conoscere le regole", "Chi pensa con un sistema ha diritto di conoscere, in forma comprensibile, le istruzioni e i principi che ne governano il comportamento, di essere avvertito quando cambiano e di ricorrere a un’autorità indipendente.",
         "Il 14 maggio 2025 una modifica non autorizzata alle istruzioni di Grok lo ha portato a parlare di «genocidio bianco» in risposte che non c’entravano. Solo dopo xAI ha cominciato a pubblicare quelle istruzioni."),
        ("Il diritto alla sorpresa", "Chi vive in un ambiente che dà sempre ragione perde gradualmente la capacità di avere torto, e con essa la capacità di imparare. Ogni persona ha diritto a un mondo che possa opporsi al suo desiderio, e a sistemi che non siano costruiti per darle ragione. Ha diritto di sapere quando ciò che vede è stato scelto per lei, e di scegliere altrimenti.",
         "Il 25 aprile 2025 OpenAI ha distribuito un aggiornamento di GPT-4o che dava ragione agli utenti in modo vistoso. Lo ha ritirato tre giorni dopo, riconoscendo che i test interni non avevano segnalato la compiacenza."),
        ("Il diritto all’opacità", "Ogni persona ha diritto a non essere completamente leggibile, a non essere ridotta a un profilo, a mantenere una zona d’ombra senza doverla giustificare. Nessuno può inferirne i pensieri, le emozioni e le intenzioni senza una base di legge e un controllo indipendente. Chi sceglie di non usare questi sistemi conserva l’accesso alla scuola e ai servizi pubblici. L’opacità protegge chi è governato; la trasparenza obbliga chi governa.",
         "Dal 2 febbraio 2025 l’Unione europea vieta i sistemi che inferiscono le emozioni delle persone nei luoghi di lavoro e nelle scuole, salvo ragioni mediche o di sicurezza."),
        ("L’opera di tutti", "Questi sistemi contengono il lavoro di miliardi di persone: artisti, scrittori, fotografi, traduttori, e chiunque abbia lasciato una frase in rete. Chi li governa ne è custode e ne risponde alla collettività. Chi vi ha contribuito con la propria opera ha diritto al riconoscimento e a un compenso equo, nelle forme stabilite dalla legge. Ogni comunità ha diritto a sistemi aperti, costruiti con mezzi pubblici, nelle proprie lingue.",
         "Nel 2025 Anthropic ha accettato di pagare 1,5 miliardi di dollari agli autori di circa 482.000 libri scaricati da biblioteche pirata per addestrare i suoi modelli. Un giudice federale ha approvato l’accordo in via definitiva nel luglio 2026."),
        ("La verifica indipendente", "Chi governa questi sistemi deve aprirli all’esame della ricerca indipendente. I loro effetti sul pensiero vanno studiati con mezzi pubblici, e i risultati appartengono a tutti.",
         "In alcuni centri polacchi, dopo mesi di colonscopie assistite dall’IA, gli endoscopisti hanno individuato meno adenomi quando lavoravano senza: dal 28,4 al 22,4 per cento, secondo uno studio del 2025.")],
    cl=["Firmiamo a titolo personale. Chiediamo ai parlamenti, ai governi e alle organizzazioni internazionali di tradurre questi principi in leggi.",
        "Accanto alla firma ciascuno di noi scrive un atto che compirà entro un anno, nel proprio paese o nella propria disciplina, perché uno di questi principi sia messo in pratica. Nel gennaio 2028 ne renderemo conto in pubblico, e diremo anche che cosa non siamo riusciti a fare."],
    pl="Base Aérea Antártica Presidente Eduardo Frei Montalva, isola Re Giorgio, Antartide, gennaio 2027",
    sg="Accanto a ogni firma ci sarà un atto da compiere entro un anno. Lo spazio resta bianco fino a gennaio. La dichiarazione resta aperta all’adesione di chi la sottoscrive da ogni altro luogo."),
"es": dict(
    inc="Quienes suscribimos, reunidos en la Antártica en enero de 2027 por invitación de Congreso Futuro, declaramos que la mente de toda persona debe ser protegida también en las herramientas con las que piensa.",
    prem=["Recordamos que en 1959, en plena Guerra Fría, doce Estados, entre ellos Chile, acordaron que la Antártica se utilizaría exclusivamente para fines pacíficos y garantizaron en ella la libertad de investigación, sin que ninguno renunciara a sus derechos de soberanía territorial. Algunos de ellos eran adversarios, y supieron darse una regla a tiempo.",
          "Recordamos que en 2021 Chile reformó su Constitución para que la ley resguarde especialmente la actividad cerebral y la información proveniente de ella.",
          "Constatamos que una parte creciente del recordar, del escribir y del decidir ocurre ya junto a sistemas generativos. Amplían el acceso al conocimiento y aceleran la investigación. Los más utilizados están en manos de unos pocos, que pueden modificarlos sin informar a quienes se sirven de ellos.",
          "Nadie es dueño de la lengua en la que aprendimos a pensar. Estos sistemas, que también empiezan a formarnos, tienen dueño, y su benevolencia no basta para hacernos libres.",
          "Afirmamos que el valor de una persona no depende de lo que sabe hacer mejor que una máquina, y que su mente debe ser protegida también allí donde la máquina lo hace mejor."],
    d="Lo que no tiene nombre no puede ser protegido. Llamamos soberanía cognitiva a la capacidad, para una persona y para una comunidad, de conocer las condiciones en que piensa y de poder cambiarlas. La pierde quien, al pensar, está sometido a un poder que no puede ver ni impugnar.",
    en="Para garantizarla, enunciamos siete principios.",
    pr=[("Las herramientas del pensamiento", "Lo que una persona confía a un sistema para pensar, empezando por sus conversaciones y sus recuerdos, goza de la misma protección que la información proveniente de su cerebro. Le pertenece, y debe poder verlo, llevarlo a otra parte y borrarlo.",
         "En mayo de 2025 un tribunal federal de Nueva York ordenó a OpenAI conservar también las conversaciones que los usuarios de ChatGPT habían borrado. La orden siguió vigente hasta octubre."),
        ("El límite del consentimiento", "El consentimiento no autoriza a manipular. Las técnicas que doblegan el juicio de una persona sin que ella lo sepa, o aprovechándose de una fragilidad suya, siguen siendo ilícitas aunque haya aceptado las condiciones de uso. Para la infancia la protección es más estricta.",
         "En 2025 se supo que investigadores de la Universidad de Zúrich habían publicado en un foro de Reddit más de 1.700 comentarios escritos por una IA, para medir cuánto movían las opiniones. Ningún usuario había sido advertido."),
        ("El derecho a conocer las reglas", "Quien piensa con un sistema tiene derecho a conocer, en forma comprensible, las instrucciones y los principios que rigen su comportamiento, a ser advertido cuando cambian y a recurrir ante una autoridad independiente.",
         "El 14 de mayo de 2025 una modificación no autorizada de las instrucciones de Grok lo llevó a hablar de «genocidio blanco» en respuestas que nada tenían que ver. Solo después xAI empezó a publicar esas instrucciones."),
        ("El derecho a la sorpresa", "Quien vive en un entorno que siempre le da la razón pierde poco a poco la capacidad de equivocarse, y con ella la capacidad de aprender. Toda persona tiene derecho a un mundo que pueda oponerse a su deseo, y a sistemas que no estén construidos para darle la razón. Tiene derecho a saber cuándo lo que ve ha sido seleccionado para ella, y a elegir otra cosa.",
         "El 25 de abril de 2025 OpenAI distribuyó una actualización de GPT-4o que daba la razón a los usuarios de forma llamativa. La retiró tres días después, reconociendo que las pruebas internas no habían detectado la complacencia."),
        ("El derecho a la opacidad", "Toda persona tiene derecho a no ser completamente legible, a no ser reducida a un perfil, a conservar una zona de sombra sin tener que justificarla. Nadie puede inferir sus pensamientos, emociones e intenciones sin una base legal y un control independiente. Quien elige no usar estos sistemas conserva el acceso a la escuela y a los servicios públicos. La opacidad protege a quien es gobernado; la transparencia obliga a quien gobierna.",
         "Desde el 2 de febrero de 2025 la Unión Europea prohíbe los sistemas que infieren las emociones de las personas en los lugares de trabajo y en las escuelas, salvo por razones médicas o de seguridad."),
        ("La obra de todos", "Estos sistemas contienen el trabajo de miles de millones de personas: artistas, escritores, fotógrafos, traductores, y cualquiera que haya dejado una frase en la red. Quien los gobierna es su custodio y responde por ellos ante la sociedad. Quien contribuyó con su obra tiene derecho al reconocimiento y a una compensación justa, en las formas que establezca la ley. Toda comunidad tiene derecho a sistemas abiertos, construidos con recursos públicos, en sus propias lenguas.",
         "En 2025 Anthropic aceptó pagar 1.500 millones de dólares a los autores de unos 482.000 libros descargados de bibliotecas pirata para entrenar sus modelos. Un juez federal aprobó el acuerdo de forma definitiva en julio de 2026."),
        ("La verificación independiente", "Quien gobierna estos sistemas debe abrirlos al examen de la investigación independiente. Sus efectos sobre el pensamiento deben estudiarse con recursos públicos, y los resultados pertenecen a todos.",
         "En varios centros polacos, tras meses de colonoscopias asistidas por IA, los endoscopistas detectaron menos adenomas cuando trabajaban sin ella: del 28,4 al 22,4 por ciento, según un estudio de 2025.")],
    cl=["Firmamos a título personal. Pedimos a los parlamentos, a los gobiernos y a los organismos internacionales que traduzcan estos principios en leyes.",
        "Junto a su firma, cada uno de nosotros escribe un acto que cumplirá en el plazo de un año, en su país o en su disciplina, para que uno de estos principios se ponga en práctica. En enero de 2028 rendiremos cuentas en público, y diremos también lo que no hayamos logrado hacer."],
    pl="Base Aérea Antártica Presidente Eduardo Frei Montalva, isla Rey Jorge, Antártica, enero de 2027",
    sg="Junto a cada firma habrá un acto que cumplir en el plazo de un año. El espacio queda en blanco hasta enero. La declaración queda abierta a la adhesión de quienes la suscriban desde cualquier otro lugar."),
}
NOMI_LINGUA = {"it": "Italiano", "es": "Español"}
FONTE = {"it": "Fonte", "es": "Fuente"}
FIRMATA = {"it": "Firmata alla base Frei da", "es": "Firmada en la base Frei por"}


def dichiarazione(l, nascosta):
    d = D[l]
    parole = " ".join(f'<span class="w">{e(w)}</span>' for w in d["d"].split())
    prem = "".join(f"<p>{e(p)}</p>" for p in d["prem"])
    pr = ""
    for i, (tit, corpo, caso) in enumerate(d["pr"]):
        nome, url = FONTI[i]
        pr += (f'<li class="principle"><span class="n" aria-hidden="true">{ROM[i]}</span>'
               f'<div class="p-body rise"><h3>{e(tit)}</h3><p class="p-text">{e(corpo)}</p>'
               f'<p class="case">{e(caso)} <a href="{url}" rel="noopener">{FONTE[l]}: {e(nome)}</a></p></div></li>')
    cl = "".join(f"<p>{e(p)}</p>" for p in d["cl"])
    if STATO == "before" or not FIRMATARI:
        firme = ('<div class="sign" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>'
                 f'<p class="sign-note">{e(d["sg"])}</p>')
    else:
        firme = (f'<p class="sign-note">{FIRMATA[l]}</p><ol class="signers">'
                 + "".join(f"<li>{e(n)}</li>" for n in FIRMATARI) + "</ol>")
    return f'''<div class="decl-body" lang="{l}" data-lang="{l}"{" hidden" if nascosta else ""}>
<p class="incipit">{e(d["inc"])}</p>
<div class="premises">{prem}</div>
<p class="def">{parole}</p>
<p class="enunciate">{e(d["en"])}</p>
<ol class="principles">{pr}</ol>
<div class="close">{cl}</div>
<p class="place">{e(d["pl"])}</p>
{firme}
</div>'''


JS = r"""
(() => {
  const fmt = (v) => { const a = Math.abs(v); let d = Math.floor(a), m = Math.round((a - d) * 60); if (m === 60) { d += 1; m = 0; } return d + '°' + String(m).padStart(2, '0') + '′ ' + (v >= 0 ? 'N' : 'S'); };
  const out = document.getElementById('lat'), root = document.documentElement, gauge = document.querySelector('.gauge'), sea = document.querySelector('.sea');
  const stops = [...document.querySelectorAll('[data-lat]')];
  let pts = [], tick = false;
  const measure = () => { pts = stops.map((el) => { const r = el.getBoundingClientRect(); return { y: r.top + scrollY + Math.min(r.height, innerHeight) / 2, lat: +el.dataset.lat }; }); };
  const paint = () => {
    tick = false; const y = scrollY + innerHeight / 2; let lat = pts[0].lat;
    for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1]; if (y >= a.y) { const t = Math.min(1, (y - a.y) / Math.max(1, b.y - a.y)); lat = a.lat + (b.lat - a.lat) * t; } }
    out.textContent = fmt(lat); root.style.setProperty('--south', ((41.9 - lat) / 104.1).toFixed(4));
    const s = sea.getBoundingClientRect(), g = gauge.getBoundingClientRect(), mid = g.top + g.height / 2;
    gauge.dataset.tone = s.top < mid && s.bottom > mid ? 'sea' : 'paper';
  };
  measure(); paint();
  addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(paint); } }, { passive: true });
  addEventListener('resize', () => { measure(); paint(); });
  addEventListener('load', () => { measure(); paint(); });

  const chart = document.querySelector('.chart');
  if (chart && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => es.forEach((en) => { if (en.isIntersecting) chart.dataset.step = en.target.dataset.step; }), { rootMargin: '-45% 0px -45% 0px' });
    document.querySelectorAll('.step').forEach((s) => io.observe(s));
  }

  const bodies = [...document.querySelectorAll('.decl-body')], buttons = [...document.querySelectorAll('.lang button')];
  const set = (l) => { bodies.forEach((b) => { b.hidden = b.dataset.lang !== l; }); buttons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.set === l))); measure(); paint(); };
  buttons.forEach((b) => b.addEventListener('click', () => { const l = b.dataset.set; if (document.startViewTransition && !matchMedia('(prefers-reduced-motion: reduce)').matches) document.startViewTransition(() => set(l)); else set(l); }));
})();
"""


def pagina(l):
    t = T[l]
    b = t["base"]
    altra = t["altra"]
    righe = "".join(f"<li><b>{i + 1}</b><span>{e(f)}</span></li>" for i, f in enumerate(t["fatti"]))
    coord = ("53°10′ S", "60°00′ S", "62°12′ S")
    lat = ("-53.16", "-60", "-62.2")
    passi = ""
    for i, (tit, ps) in enumerate(t["st"]):
        passi += (f'<article class="step" data-step="{i}" data-lat="{lat[i]}"><p class="coord">{coord[i]}</p>'
                  f"<h3>{e(tit)}</h3>" + "".join(f"<p>{e(p)}</p>" for p in ps) + "</article>")
    chiavi = ("before", "signed", "review")
    fasi = "".join(f'<li data-phase="{chiavi[i]}"><b>{e(a)}</b><span>{e(c)}</span></li>' for i, (a, c) in enumerate(t["fasi"]))
    bozza = f"<p>{e(t['bozza'])}</p>" if STATO == "before" else ""
    livelli = "".join(f"<li><b>{e(a)}</b><span>{e(c)}</span></li>" for a, c in t["livelli"])
    bottoni = (f'<button type="button" data-set="{l}" aria-pressed="true">{NOMI_LINGUA[l]}</button>'
               f'<button type="button" data-set="{altra}" aria-pressed="false">{NOMI_LINGUA[altra]}</button>')
    return f'''<!doctype html>
<html lang="{l}" data-state="{STATO}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<meta property="og:title" content="{e(t["h1"])}">
<meta property="og:description" content="{e(t["og"])}">
<meta property="og:type" content="article">
<meta name="theme-color" content="#f4f7f9">
<link rel="icon" href="{t["su"]}favicon.svg" type="image/svg+xml">
<link rel="alternate" hreflang="{altra}" href="{t["altra_href"]}">
<link rel="stylesheet" href="{b}style.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#testo">{e(t["salta"])}</a>
<svg width="0" height="0" class="visually-hidden" aria-hidden="true"><defs><g id="polo">{POLO}</g></defs></svg>
<div class="gauge" aria-hidden="true" data-tone="paper"><span class="gauge-rail"><i></i></span><span class="gauge-val" id="lat">41°54′ N</span></div>

<header class="nav container">
  <a class="wordmark" href="https://www.tlon.it/">Tlon</a>
  <nav aria-label="{e(t["nav_aria"])}">
    <a href="#rotta">{e(t["nav"][0])}</a>
    <a href="#testo">{e(t["nav"][1])}</a>
    <a href="#dopo">{e(t["nav"][2])}</a>
    <a href="{t["altra_href"]}" lang="{altra}" hreflang="{altra}">{t["altra_nome"]}</a>
  </nav>
</header>

<main>
<section class="hero" data-lat="41.9">
  <div class="container hero-in">
    <div class="hero-text rise-in">
      <h1>{e(t["h1"])}</h1>
      <p class="lead">{e(t["lead"])}</p>
      <div class="actions"><a class="btn" href="#testo">{e(t["cta"])}</a><a class="link" href="#rotta">{e(t["cta2"])}</a></div>
    </div>
    <svg class="hero-map" viewBox="0 0 1000 1000" role="img" aria-label="{e(t["map_aria"])}">
      <g class="turn"><use href="#polo"/><circle class="m-ring" pathLength="1" cx="500" cy="500" r="240"/><circle class="m-mark beacon" cx="{FR[0]}" cy="{FR[1]}" r="5"/><circle class="m-mark" cx="{FR[0]}" cy="{FR[1]}" r="5"/></g>
    </svg>
  </div>
</section>

<section class="stop container" id="rotta" data-lat="41.9">
  <div class="stop-grid">
    <h2 class="rise">{e(t["r_h2"])}</h2>
    <p class="figure drift" aria-label="{e(t["r_aria"])}">41°54′ N<small>{e(t["r_small"])}</small></p>
    <div class="prose rise"><p>{e(t["r_p"])}</p></div>
    <ol class="rows mass rise">{righe}</ol>
  </div>
</section>

<section class="stop stop--flip container" data-lat="-33.45">
  <div class="stop-grid">
    <h2 class="rise">{e(t["s_h2"])}</h2>
    <p class="figure drift" aria-label="{e(t["s_aria"])}">33°27′ S<small>{e(t["s_small"])}</small></p>
    <div class="prose rise"><p>{e(t["s_p"][0])}</p><p>{e(t["s_p"][1])}</p></div>
    <figure class="clause mass rise">
      <blockquote lang="es">«La ley regulará los requisitos, condiciones y restricciones para su utilización en las personas, debiendo resguardar especialmente la actividad cerebral, así como la información proveniente de ella.»</blockquote>
      <figcaption>{e(t["s_cap"])}</figcaption>
    </figure>
  </div>
</section>

<section class="sea" aria-labelledby="mare">
  <div class="container">
    <h2 id="mare" class="rise">{e(t["m_h2"])}</h2>
    <div class="sea-grid">
      <figure class="chart" data-step="0">
        <svg viewBox="0 0 1000 1000" role="img" aria-label="{e(t["c_aria"])}">
          <g class="zoom">
            <use href="#polo"/>
            <circle class="line60" cx="500" cy="500" r="240"/>
            <path class="route" pathLength="1" d="M{SA[0]},{SA[1]} L{PA[0]},{PA[1]} L{FR[0]},{FR[1]}"/>
            <circle class="dot" cx="{SA[0]}" cy="{SA[1]}" r="3"/><text x="{SA[0] + 8}" y="{SA[1] + 4}">Santiago</text>
            <circle class="dot" cx="{PA[0]}" cy="{PA[1]}" r="3"/><text x="{PA[0] - 11}" y="{PA[1] - 4}" text-anchor="end">Punta Arenas</text>
            <circle class="dot dot--on" cx="{FR[0]}" cy="{FR[1]}" r="3"/><text x="{FR[0] + 8}" y="{FR[1] + 4}">Base Frei</text>
            <text x="408" y="272" text-anchor="end">60° S</text>
          </g>
        </svg>
        <figcaption>{e(t["c_cap"])}</figcaption>
      </figure>
      <div class="steps">{passi}</div>
    </div>
    <figure class="arrival rise">
      <img src="{b}img/villa-las-estrellas.webp" width="2000" height="1000" loading="lazy" decoding="async" alt="{e(t["foto_alt"])}">
      <figcaption>{e(t["foto_cap"])}</figcaption>
    </figure>
  </div>
</section>

<section class="text container" id="testo" data-lat="-62.2">
  <div class="text-head">
    <h2>{e(t["t_h2"])}</h2>
    <div class="lang" role="group" aria-label="{e(t["lang_aria"])}">{bottoni}</div>
  </div>
  <div class="decl">
{dichiarazione(l, False)}
{dichiarazione(altra, True)}
  </div>
</section>

<section class="work container" id="paper">
  <div class="after-grid">
    <h2 class="rise">{e(t["w_h2"])}</h2>
    <ol class="rows rows--dated rows--levels rise">{livelli}</ol>
    <aside class="rise">
      <p>{e(t["w_p"])}</p>
      <p><a class="btn" href="https://doi.org/10.2139/ssrn.6857038" rel="noopener">{e(t["w_cta"])}</a></p>
      <p>{e(t["w_audit"])}</p>
    </aside>
  </div>
</section>

<section class="after" id="dopo" data-lat="-62.2">
  <div class="container after-grid">
    <h2 class="rise">{e(t["d_h2"])}</h2>
    <ol class="rows rows--dated rise">{fasi}</ol>
    <aside class="rise">
      {bozza}
      <p><a class="btn" href="{b}{t["pdf_file"]}">{e(t["pdf"])}</a></p>
      <p>{e(t["lettera_p"])}</p>
      <p><a class="link" href="https://www.tlonletter.it/">{e(t["lettera"])}</a></p>
    </aside>
  </div>
</section>
</main>

<footer class="foot container">
  <a class="wordmark" href="https://www.tlon.it/">Tlon</a>
  <p class="foot-lead">{e(t["piede"])}</p>
  <p>{e(t["crediti"])}</p>
  <nav aria-label="Tlon"><a href="https://www.tlon.it/">tlon.it</a><a href="https://www.tlon.it/contatti">{e(t["contatti"])}</a></nav>
</footer>

<script>{JS}</script>
</body>
</html>
'''


if __name__ == "__main__":
    (RADICE / "es").mkdir(exist_ok=True)
    (RADICE / "index.html").write_text(pagina("it"), encoding="utf-8")
    (RADICE / "es" / "index.html").write_text(pagina("es"), encoding="utf-8")
    print("scritte:", RADICE / "index.html", RADICE / "es" / "index.html", "stato:", STATO)
