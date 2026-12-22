# Home page italiana, stringhe dell'interfaccia e i due strumenti (originale o stampa, riconoscere la tecnica).
# Solo fatti dalla scheda dello store e da screenshot reali dell'app. Niente valutazioni, prezzi, numeri di utenti o percentuali di precisione.

HOME = dict(
    name="Italiano",
    locale="it_IT",
    badge="it-it",
    hubs=dict(k1="/it/tecniche-pittoriche/", k2="/it/e-originale/", k3="/it/guide/",
              t1="/it/originale-o-stampa/", t2="/it/riconoscere-la-tecnica/"),
    title="Painting Identifier: riconoscere un quadro da una foto",
    desc=("Fotografa un dipinto e scopri autore, data, tecnica, periodo e dove si trova oggi. Guide gratuite: "
          "originale o stampa, firme, età e tecniche pittoriche."),
    nav=dict(k1="Tecniche pittoriche", k2="È originale?", k3="Guide", t1="Originale o stampa?", get="Scarica l'app"),
    eyebrow="Riconoscimento dipinti con l'IA per iPhone e Android",
    h1="Riconosci qualsiasi quadro da una foto",
    sub=("Inquadra un dipinto in un museo, in una galleria, in un libro o sulla parete di casa. Painting Identifier "
         "ti dice chi l'ha dipinto, quando, con quale tecnica e in che periodo, dove si trova oggi e qual è la sua "
         "storia, e poi ti permette di fare altre domande in chat."),
    compat="Gratis su iPhone e Android · iOS 17.5+ · Abbonamento Premium",
    qr="Inquadra per scaricare l'app",
    ex_h2="Risposte reali dell'app",
    ex_lead=("Queste sono schermate reali di Painting Identifier: una sola foto e l'app risponde con autore, data, "
             "tecnica, luogo, periodo, collocazione attuale e storia dell'opera."),
    ex=[(1, "L'urlo"), (2, "Napoleone valica le Alpi"), (4, "La torre di Babele")],
    k1_h2="Come riconoscere le tecniche pittoriche",
    k1_lead=("Olio, acrilico, acquerello, gouache, tempera, affresco, pastello e inchiostro lasciano ciascuno "
             "indizi visibili. Scopri cosa osservare sulla superficie, sui bordi e sul retro."),
    k2_h2="Il tuo quadro è un originale?",
    k2_lead=("Originale o stampa, quanti anni ha, di chi è la firma e cosa significano le etichette sul retro: "
             "controlli pratici da fare a casa prima di chiamare un esperto."),
    k3_h2="Guide per identificare un dipinto e fare ricerche",
    tools_h2="Strumenti gratuiti",
    t1_h2="Originale o stampa? Fai il test in 8 domande",
    t1_p=("Rispondi a otto domande veloci su materia pittorica, bordi, puntini, numerazione e retro dell'opera e "
          "scopri se gli indizi indicano un originale dipinto a mano o una riproduzione."),
    t1_btn="Inizia il test",
    t2_h2="Che tecnica è? Prova il riconoscitore di tecnica",
    t2_p=("Cinque domande su supporto, lucentezza, materia, colore e crepe suggeriscono se hai davanti un olio, "
          "un acrilico, un acquerello, una gouache, una tempera, un affresco, un pastello o un inchiostro."),
    t2_btn="Trova la tecnica",
    how_h2="Come funziona",
    steps=[
        ("Scatta o carica una foto", "Fotografa il dipinto di fronte oppure scegli un'immagine dalla galleria. "
         "Funziona con quadri nei musei, nelle gallerie, nei libri e a casa."),
        ("Leggi la risposta", "L'app risponde in una chat con autore, data, tecnica, luogo, periodo, dove si "
         "trova oggi il dipinto e la sua storia."),
        ("Fai altre domande", "Vuoi saperne di più sullo stile, sui simboli o sulla vita dell'artista? Scrivi la "
         "tua domanda e continua la conversazione."),
    ],
    features_h2="Cosa ottieni",
    features=[
        ("Autore e data", "Chi l'ha dipinto e quando, con il periodo e il movimento artistico a cui appartiene."),
        ("Tecnica e luogo", "Olio su tela, tempera su tavola o affresco, e dove è stata realizzata l'opera."),
        ("Dove si trova oggi", "La collocazione attuale del dipinto, ad esempio il museo o la collezione che lo conserva."),
        ("La storia dell'opera", "Storia, committenza e significato del dipinto, spiegati in modo semplice."),
        ("Domande in chat", "Chiedi dello stile, dei dettagli, dei simboli o di altre opere dell'artista nella stessa chat."),
        ("Nella tua lingua", "L'app è disponibile in italiano, inglese, turco, tedesco, spagnolo, francese, "
         "portoghese, giapponese e altre lingue."),
    ],
    shots_alt=[
        "Painting Identifier risponde su L'urlo di Edvard Munch: autore, data, tecnica, luogo e storia",
        "Painting Identifier risponde su Napoleone valica le Alpi di Jacques-Louis David",
        "Painting Identifier risponde su La torre di Babele di Pieter Bruegel il Vecchio",
    ],
    faq_h2="Domande frequenti",
    faq=[
        ("Come si riconosce un quadro da una foto?",
         "Apri Painting Identifier, scatta una foto del dipinto o caricala dalla galleria: l'app risponde con "
         "autore, data, tecnica, periodo, collocazione attuale e storia dell'opera. Fotografa di fronte, con luce "
         "uniforme e con tutto il quadro nell'inquadratura."),
        ("Funziona anche con i quadri di casa, non solo con quelli famosi?",
         "Sì, puoi fotografare qualsiasi dipinto, anche quello appeso in salotto o riprodotto in un libro. Le opere "
         "note sono le più facili da identificare; per un quadro sconosciuto o non firmato l'app descrive lo stile, "
         "il periodo e la tecnica probabili, un buon punto di partenza per ulteriori ricerche."),
        ("L'app può dirmi quanto vale il mio quadro?",
         "No. Painting Identifier identifica e spiega i dipinti, ma non li valuta né li autentica. Per una stima "
         "rivolgiti a un perito d'arte qualificato e indipendente o a una casa d'aste affidabile."),
        ("Può dirmi se il mio quadro è un originale o una stampa?",
         "L'app non autentica le opere d'arte. Il nostro test gratuito originale o stampa e le guide ti mostrano "
         "cosa osservare, come retini di puntini, rilievo delle pennellate e numeri di tiratura, ma solo l'esame "
         "di un esperto può confermare un originale."),
        ("Posso fare domande sul dipinto?",
         "Sì. Dopo la prima risposta puoi scrivere altre domande nella chat, ad esempio sul simbolismo, sulla "
         "tecnica o su altre opere dello stesso artista."),
        ("In quali lingue è disponibile l'app?",
         "L'interfaccia dell'app è disponibile in italiano, inglese, turco, tedesco, spagnolo, francese, "
         "portoghese, giapponese e altre lingue."),
        ("Painting Identifier è gratis?",
         "L'app si scarica gratis su iPhone e Android. Alcune funzioni richiedono un abbonamento Premium; consulta "
         "la scheda su App Store o Google Play per le opzioni attuali."),
    ],
    cta_h2="Scopri cosa stai guardando",
    cta_p="Fotografa un dipinto e scopri in pochi secondi autore, data, tecnica e storia, poi chiedi tutto quello che vuoi.",
    footer_app="L'app",
    footer_k1="Tecniche",
    footer_more="Altro",
    footer_legal="Note legali",
    privacy="Informativa sulla privacy",
    terms="Condizioni d'uso",
    copyright="Painting Identifier",
    sticky="Riconosci un quadro",
    home="Home",
    related="Guide correlate",
    updated="Aggiornato",
    inline_cta="Hai un quadro davanti a te? Fotografalo con Painting Identifier e fai tutte le domande che vuoi.",
    back="Indietro",
    example="Schermata reale dell'app Painting Identifier",
    facts="In sintesi",
    credit="Foto",
    hub=dict(
        k1=("Tecniche pittoriche: come riconoscere la tecnica di un quadro",
            "Come distinguere olio, acrilico, acquerello, gouache, tempera, affresco, pastello e inchiostro da "
            "supporto, lucentezza, materia e crepe, con esempi famosi.",
            "Le tecniche pittoriche e come riconoscerle",
            "Ogni tecnica lascia le sue impronte: il modo in cui la luce si posa sulla superficie, come si accumula "
            "il colore, come si crepa e su che cosa è stato dipinto. Queste guide ti mostrano cosa osservare, quali "
            "tecniche si confondono facilmente e come controllare senza rovinare nulla."),
        k2=("Il mio quadro è originale? Controlli da fare a casa",
            "Originale o stampa, giclée o dipinto a mano, quanti anni ha, di chi è la firma e cosa rivela il "
            "retro: controlli pratici prima di rivolgerti a un esperto.",
            "È originale? Identifica il quadro che possiedi",
            "Hai trovato un quadro in soffitta, l'hai ereditato o comprato al mercatino? Inizia da qui. Queste guide "
            "ti accompagnano tra gli indizi materiali sul fronte, sui bordi e sul retro, spiegano cosa possono e "
            "non possono dimostrare e ti dicono quando chiamare un professionista."),
        k3=("Guide: identificare, studiare e documentare un dipinto",
            "Guide passo passo per identificare un dipinto da un'immagine o da una descrizione, opere non firmate, "
            "stato di conservazione, foto, perizie e provenienza.",
            "Guide per identificare un dipinto e fare ricerche",
            "Dalla ricerca inversa per immagini a un dossier completo sulla provenienza, queste guide coprono la "
            "parte di ricerca: come trovare un dipinto, come documentarlo bene e come lavorare con periti e "
            "restauratori."),
    ),
    t1=dict(
        title="Originale o stampa? Test gratuito in 8 domande per quadri",
        desc=("Il tuo quadro è dipinto a mano o è una riproduzione? Rispondi a 8 domande su materia, puntini, "
              "bordi, numerazione e retro e scopri dove puntano gli indizi."),
        h1="Originale o stampa? Un test in 8 domande",
        intro=("Osserva il dipinto con una buona luce, con una lente d'ingrandimento o lo zoom del telefono se ne hai "
               "uno, e rispondi sinceramente a ogni domanda. Scegli \"Non so\" quando non riesci a capirlo: non "
               "conta né a favore né contro."),
        yes="Sì",
        no="No",
        unsure="Non so",
        btn="Verifica",
        result="Risultato",
        qs=[
            ("texture", "Illuminando la superficie di lato, vedi pennellate in rilievo, creste o grumi di "
             "colore?", 2),
            ("dots", "Con una lente, vedi un retino regolare di minuscoli puntini colorati (come la foto di una "
             "rivista) invece di pennellate continue?", -2),
            ("edges", "Il colore prosegue sui bordi laterali della tela, con pennellate irregolari dove la tela "
             "gira sul telaio?", 1),
            ("uniform", "L'intera superficie è perfettamente piatta, con la stessa identica lucentezza ovunque, "
             "anche dove l'immagine mostra pennellate spesse?", -1),
            ("signature", "La firma è scritta con un colore che sta sopra la superficie, invece di essere "
             "stampata piatta nell'immagine?", 1),
            ("edition", "C'è un numero come 25/200, la parola 'giclée', 'stampa' o il timbro di un editore sul "
             "fronte, sul margine o sul retro?", -2),
            ("back", "Il retro mostra tela o legno invecchiati, vecchie etichette, scritte a mano o segni "
             "lasciati da telaio o cornice?", 1),
            ("paper", "L'immagine è su carta o cartoncino sottile con un bordo bianco pulito, non dipinto, "
             "stampato tutto intorno?", -1),
        ],
        levels=[
            (-11, "Probabilmente una stampa o una riproduzione",
             "Diversi indizi indicano un'immagine stampata: retino di puntini, numeri di tiratura, superficie "
             "piatta e uniforme o un bordo stampato. Potrebbe comunque essere ritoccata a mano con pennellate, e "
             "una stampa d'arte originale (acquaforte, litografia, serigrafia) può avere un valore proprio. Un test "
             "non è un'autenticazione: se l'opera è importante per te, mostrala a un perito qualificato."),
            (-1, "Non è chiaro: guarda meglio",
             "Gli indizi sono contrastanti o eri incerto su diversi punti. Esamina la superficie con una lente e a "
             "luce radente, controlla il retro e leggi la nostra guida per distinguere un originale da una stampa. "
             "Un test non è un'autenticazione: un perito o un restauratore può esaminarla come si deve."),
            (3, "Indizi di un dipinto originale",
             "Le risposte indicano colore steso a mano: materia reale, bordi dipinti, firma dipinta e retro "
             "invecchiato. Fa pensare a un quadro fatto a mano, ma non dice chi l'ha dipinto, quando o quanto vale. "
             "Un test non è un'autenticazione: per attribuzione e valore consulta un perito qualificato."),
        ],
        body="""<h2>Come funziona il test</h2>
<p>Ogni risposta aggiunge o toglie punti. Gli indizi di colore steso a mano, come pennellate in rilievo, colore che prosegue sui bordi della tela, una firma che sta sopra la superficie e un retro invecchiato, fanno salire il punteggio. Gli indizi di un processo di stampa, come un retino regolare di puntini, un numero di tiratura, una superficie perfettamente uniforme o un bordo bianco stampato, lo fanno scendere. Rispondere "Non so" non assegna punti, così il risultato riflette solo ciò che hai davvero potuto vedere.</p>
<h2>Come osservare la superficie</h2>
<p>Se puoi farlo in sicurezza, stacca il quadro dalla parete e mettilo vicino a una finestra o sotto una sola lampada. Tieni una torcia o la luce del telefono quasi parallela alla superficie. Questa <b>luce radente</b> proietta un'ombra dietro ogni cresta di colore. Un olio o un acrilico dipinto a mano mostra di solito una materia irregolare che segue le forme del soggetto. Una stampa è piatta, oppure ha un rilievo che non corrisponde all'immagine, come la trama della tela stampata nel disegno o un gel trasparente steso a caso con movimenti circolari.</p>
<p>Poi usa una lente d'ingrandimento, un contafili o la modalità macro del telefono. Le litografie offset e le stampe tipo rivista sono fatte di minuscoli puntini disposti a rosetta. Le stampe a getto d'inchiostro e giclée mostrano una nebulizzazione fine e casuale di punti, più visibile nelle zone chiare e nei cieli. Il colore, invece, forma pennellate continue, con tinte mescolate all'interno della stessa pennellata e talvolta peli del pennello o polvere intrappolati nello strato.</p>
<h2>Perché il retro è importante</h2>
<p>Il retro di un dipinto è spesso più difficile da falsificare del fronte. La tela vecchia scurisce e diventa fragile, i telai in legno si ritirano e accumulano segni, e negli anni si sommano le etichette di corniciai, mercanti e mostre. Una tela bianchissima tessuta a macchina su un telaio nuovo, graffettata sul retro, non esclude un originale, ma rende improbabile un dipinto antico. La nostra guida al retro del quadro spiega il significato delle etichette e dei timbri più comuni.</p>
<h2>Casi difficili</h2>
<ul>
<li><b>Stampe ritoccate a mano:</b> una tela stampata con pennellate aggiunte sopra. Cerca un rilievo che ignora l'immagine sottostante e puntini visibili nelle zone piatte.</li>
<li><b>Oleografie:</b> cromolitografie ottocentesche verniciate e goffrate per imitare i dipinti a olio. La trama della tela è impressa nella carta e i puntini si vedono con la lente.</li>
<li><b>Stampe d'arte originali:</b> acqueforti, xilografie, litografie e serigrafie realizzate dall'artista o con lui sono originali a pieno titolo, anche se numerate.</li>
<li><b>Copie:</b> una copia dipinta a mano di un quadro famoso supera il test della materia, ma non è comunque l'originale.</li>
</ul>
<p>Usa il risultato come indicazione su dove guardare dopo, non come un verdetto. Se il dipinto potrebbe essere importante, un perito qualificato o un restauratore di dipinti può confermare di che cosa si tratta.</p>""",
        faq=[
            ("Una stampa può avere pennellate in rilievo?",
             "Sì. Molte riproduzioni su tela vengono ripassate con gel trasparente o acrilico per imitare "
             "l'impasto, e alcune sono ritoccate a mano con colore vero. Controlla se il rilievo segue l'immagine "
             "e cerca i puntini nelle zone lisce."),
            ("Una stampa numerata non vale niente?",
             "Non per forza. Una stampa originale realizzata dall'artista, o una tiratura limitata firmata da un "
             "artista ricercato, può avere valore. Le riproduzioni decorative prodotte in serie di solito valgono "
             "poco sul mercato."),
            ("Un punteggio alto dimostra che il mio quadro è autentico?",
             "No. Suggerisce che il colore è stato steso a mano, ma non chi l'ha dipinto né quando. Attribuzione "
             "e autenticità richiedono l'esame di un esperto."),
        ],
    ),
    t2=dict(
        title="Riconoscere la tecnica: olio, acrilico, acquerello o gouache?",
        desc=("Non sai con che cosa è stato dipinto il tuo quadro? Rispondi a 5 domande su supporto, lucentezza, "
              "materia, colore e crepe e trova la tecnica più probabile."),
        h1="Riconoscere la tecnica: con cosa è dipinto questo quadro?",
        intro=("Osserva il dipinto alla luce del giorno e da un'angolazione bassa, poi scegli la risposta più "
               "adatta. Ogni risposta indica una tecnica e quella con più punti è la più probabile."),
        btn="Trova la tecnica",
        result="Più probabile",
        read="Leggi la guida",
        retake="Ricomincia",
        qs=[
            ("surface", "Su che cosa è dipinto?", [
                ("Tela tesa su un telaio di legno", "oil-painting"),
                ("Una tavola di legno rigida con una preparazione bianca liscia, a volte con foglia d'oro", "tempera"),
                ("Carta, spesso un po' ruvida, magari ondulata", "watercolor"),
                ("Un muro intonacato o un pezzo di intonaco staccato da un muro", "fresco"),
            ]),
            ("sheen", "Come riflette la luce la superficie?", [
                ("Lucido o satinato profondo e ricco, come legno verniciato", "oil-painting"),
                ("Un satinato uniforme, leggermente plastico", "acrylic-painting"),
                ("Del tutto opaco e vellutato, come un poster", "gouache"),
                ("Polveroso e gessoso, senza alcuna lucentezza", "pastel"),
            ]),
            ("texture", "Com'è il colore visto da vicino?", [
                ("Pennellate spesse e cremose, con creste morbide che conservano i segni del pennello", "oil-painting"),
                ("Pennellate spesse con bordi netti e gommosi, come se si fossero fissate in fretta", "acrylic-painting"),
                ("Sottile e trasparente: la carta si intravede attraverso il colore", "watercolor"),
                ("Linee e velature nere o grigie, da pennellate nette a sfumature come nebbia", "ink-painting"),
            ]),
            ("color", "Come si comportano i colori?", [
                ("Profondità luminosa, come se la luce attraversasse più strati", "oil-painting"),
                ("Campiture piatte e coprenti, con colori chiari stesi in modo netto sopra quelli scuri", "gouache"),
                ("Velature morbide, aloni e bordi dove il colore bagnato si è allargato", "watercolor"),
                ("Tratti di colore puro che sembrano gesso e potrebbero sbavare", "pastel"),
            ]),
            ("age", "Ci sono crepe o segni dell'età?", [
                ("Una rete fine di crepe su tutta la superficie", "oil-painting"),
                ("Minuscoli tratteggi e crepe sottili su una vecchia tavola di legno", "tempera"),
                ("Nessuna crepa, colori vivaci e freschi, sembra piuttosto moderno", "acrylic-painting"),
                ("Lacune d'intonaco, macchie o giunture dove si uniscono porzioni di muro", "fresco"),
            ]),
        ],
        body="""<h2>Come funziona il riconoscitore di tecnica</h2>
<p>Ogni tecnica pittorica è semplicemente pigmento tenuto insieme da un legante, ed è il legante a decidere l'aspetto del colore e il modo in cui invecchia. L'olio siccativo dà profondità e lucentezza; il polimero acrilico asciuga in fretta in una pellicola plastica flessibile; la gomma arabica mantiene trasparente l'acquerello e opaca la gouache; il tuorlo d'uovo fa asciugare la tempera rapidamente in tratti sottili; l'intonaco di calce fissa i pigmenti dell'affresco nel muro; il pastello non ha quasi legante; e la pittura a inchiostro si basa su nerofumo o pigmento in acqua e colla. Le tue risposte indicano la tecnica il cui comportamento tipico corrisponde meglio a ciò che vedi.</p>
<h2>Consigli per rispondere meglio</h2>
<ul>
<li><b>Usa la luce radente.</b> Una luce bassa e laterale rivela impasti, segni del pennello e crepe che di fronte non si vedono.</li>
<li><b>Guarda i bordi.</b> I lati di una tela o i margini di un foglio mostrano spesso il colore in modo più sincero del centro, senza vernice né cornice.</li>
<li><b>Non farti ingannare dal vetro.</b> Le opere su carta sono di solito incorniciate sotto vetro, che le fa sembrare più lucide di quanto siano. Valuta la lucentezza solo sulla superficie senza vetro.</li>
<li><b>Non fare prove con acqua o solventi.</b> Strofinare un angolo con un panno umido può sciogliere la gouache, sbavare il pastello o asportare la vernice. Lascia le prove con i solventi a un restauratore.</li>
</ul>
<h2>Confusioni frequenti</h2>
<p>Olio e acrilico sono la coppia più spesso confusa, soprattutto nelle opere moderne. I colori acrilici sono in vendita per gli artisti dagli anni Cinquanta, quindi un dipinto datato con certezza a prima di allora non sarà un acrilico. Acquerello e gouache sono entrambi a base d'acqua e spesso usati insieme sullo stesso foglio; la trasparenza è la differenza chiave. Le vecchie tavole a tempera verniciate possono sembrare oli, e molti dipinti del Quattrocento e del Cinquecento combinano le due tecniche. La tecnica mista è comune, quindi considera il risultato come la tecnica principale più probabile e non come l'unica.</p>
<p>Se hai una foto dell'opera, anche Painting Identifier può suggerire la tecnica insieme ad autore, data e periodo, e puoi fare una domanda in più su come è stata dipinta. In ogni caso, usa il risultato come punto di partenza: un restauratore di dipinti può confermare la tecnica con l'ingrandimento, la luce UV e, se serve, analisi scientifiche.</p>""",
        faq=[
            ("Un dipinto può usare più di una tecnica?",
             "Sì. Acquerello con lumeggiature a gouache, abbozzo a tempera con velature a olio e pastello sopra la "
             "gouache sono tutte combinazioni comuni. Il quiz indica la tecnica che corrisponde meglio all'aspetto "
             "generale."),
            ("Come distinguo l'olio dall'acrilico senza rovinare il quadro?",
             "Osserva lucentezza, materia e bordi, controlla la data e il retro della tela e confronta con la "
             "nostra guida olio o acrilico. Evita le prove con i solventi: se servono, un restauratore può farle "
             "in sicurezza."),
            ("Perché la tecnica è importante?",
             "Aiuta a datare l'opera, indica come pulirla, incorniciarla e conservarla, ed è una delle prime cose "
             "che un perito o un restauratore vorrà sapere."),
        ],
    ),
    disclaimer=("Le identificazioni su questo sito e nell'app hanno scopo educativo. Per valore, autenticità o "
                "restauro di un dipinto, rivolgiti a un perito o a un restauratore qualificato."),
    not_found=("Pagina non trovata",
               "La pagina che cercavi non esiste o è stata spostata. Prova le tecniche pittoriche, il test "
               "originale o stampa o le nostre guide."),
)
