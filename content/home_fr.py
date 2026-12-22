# Page d'accueil française, chaînes d'interface et les deux outils (original ou reproduction, identifier la technique).
# Uniquement des faits issus de la fiche store et de vraies captures. Pas de notes, prix, nombre d'utilisateurs ni précision.

HOME = dict(
    name="Français",
    locale="fr_FR",
    badge="fr-fr",
    hubs=dict(k1="/fr/techniques-de-peinture/", k2="/fr/est-ce-un-original/", k3="/fr/guides/",
              t1="/fr/original-ou-reproduction/", t2="/fr/identifier-la-technique/"),
    title="Painting Identifier : reconnaître un tableau à partir d'une photo",
    desc="Photographiez un tableau pour connaître l'artiste, la date, la technique, la période et le lieu actuel. Guides : original ou reproduction, signature, âge.",
    nav=dict(k1="Techniques de peinture", k2="Est-ce un original ?", k3="Guides", t1="Original ou reproduction ?",
             get="Télécharger l'app"),
    eyebrow="Identification de tableaux par IA sur iPhone et Android",
    h1="Identifiez n'importe quel tableau avec une photo",
    sub=("Pointez votre appareil vers un tableau dans un musée, une galerie, un livre ou sur votre propre mur. "
         "Painting Identifier vous dit qui l'a peint, quand, avec quelle technique et à quelle période, où il se "
         "trouve aujourd'hui et quelle est son histoire, puis vous permet de poser d'autres questions dans un chat."),
    compat="Gratuit sur iPhone et Android · iOS 17.5+ · Abonnement Premium",
    qr="Scannez pour obtenir l'app",
    ex_h2="De vraies réponses de l'application",
    ex_lead=("Voici de vrais écrans de Painting Identifier : une seule photo, et l'application répond avec "
             "l'artiste, la date, la technique, le lieu, la période, l'emplacement actuel et l'histoire de l'œuvre."),
    ex=[(1, "Le Cri"), (2, "Bonaparte franchissant le Grand-Saint-Bernard"), (4, "La Tour de Babel")],
    k1_h2="Reconnaître les techniques de peinture",
    k1_lead=("Huile, acrylique, aquarelle, gouache, tempera, fresque, pastel et encre laissent chacune des indices "
             "visibles. Apprenez quoi regarder à la surface, sur les bords et au dos."),
    k2_h2="Votre tableau est-il un original ?",
    k2_lead=("Original ou reproduction, âge, signature, étiquettes au dos : des vérifications pratiques à faire "
             "chez vous avant de consulter un expert."),
    k3_h2="Guides pour identifier et documenter un tableau",
    tools_h2="Outils gratuits",
    t1_h2="Original ou reproduction ? Le test en 8 questions",
    t1_p=("Répondez à huit questions rapides sur la texture, les bords, les points d'impression, la numérotation "
          "et le dos de l'œuvre, et voyez si les indices désignent un original peint à la main ou une reproduction."),
    t1_btn="Commencer le test",
    t2_h2="Quelle technique ? Essayez l'outil d'identification",
    t2_p=("Cinq questions sur le support, la brillance, la texture, les couleurs et les craquelures indiquent s'il "
          "s'agit d'huile, d'acrylique, d'aquarelle, de gouache, de tempera, de fresque, de pastel ou d'encre."),
    t2_btn="Trouver la technique",
    how_h2="Comment ça marche",
    steps=[
        ("Prenez ou importez une photo", "Photographiez le tableau bien de face, ou choisissez une image de votre "
         "galerie. Cela fonctionne au musée, en galerie, dans un livre et à la maison."),
        ("Lisez la réponse", "L'application répond dans un chat avec l'artiste, la date, la technique, le lieu, la "
         "période, l'endroit où se trouve le tableau aujourd'hui et son histoire."),
        ("Posez d'autres questions", "Le style, la symbolique, la vie de l'artiste ? Tapez votre question et "
         "poursuivez la conversation."),
    ],
    features_h2="Ce que vous obtenez",
    features=[
        ("Artiste et date", "Qui l'a peint et quand, avec la période et le mouvement artistique auquel il appartient."),
        ("Technique et lieu", "Huile sur toile, tempera sur bois ou fresque, et l'endroit où l'œuvre a été réalisée."),
        ("Où il se trouve", "La situation actuelle du tableau, par exemple le musée ou la collection qui le conserve."),
        ("L'histoire de l'œuvre", "L'histoire du tableau, sa commande et sa signification, expliquées simplement."),
        ("Questions dans le chat", "Interrogez l'app sur le style, les détails, les symboles ou les autres œuvres de "
         "l'artiste dans le même chat."),
        ("Dans votre langue", "L'application est traduite en français, anglais, turc, allemand, espagnol, portugais, "
         "italien, japonais et d'autres langues."),
    ],
    shots_alt=[
        "Painting Identifier répond à propos du Cri d'Edvard Munch : artiste, date, technique, lieu et histoire",
        "Painting Identifier répond à propos de Bonaparte franchissant le Grand-Saint-Bernard de Jacques-Louis David",
        "Painting Identifier répond à propos de La Tour de Babel de Pieter Bruegel l'Ancien",
    ],
    faq_h2="Questions fréquentes",
    faq=[
        ("Comment identifier un tableau à partir d'une photo ?",
         "Ouvrez Painting Identifier, photographiez le tableau ou importez une image de votre galerie : "
         "l'application répond avec l'artiste, la date, la technique, la période, l'emplacement actuel et "
         "l'histoire. Photographiez bien de face, sous une lumière égale, avec tout le tableau dans le cadre."),
        ("Cela marche-t-il aussi avec mes tableaux, pas seulement les célèbres ?",
         "Oui, vous pouvez photographier n'importe quel tableau, y compris celui de votre salon ou d'un livre. Les "
         "œuvres connues sont les plus faciles à nommer ; pour un tableau inconnu ou non signé, l'application décrit "
         "le style, la période et la technique probables, un bon point de départ pour vos recherches."),
        ("L'application peut-elle me dire combien vaut mon tableau ?",
         "Non. Painting Identifier identifie et explique les tableaux ; elle ne les estime pas et ne les "
         "authentifie pas. Pour une estimation, adressez-vous à un expert en art indépendant et qualifié ou à une "
         "maison de ventes reconnue."),
        ("Peut-elle dire si mon tableau est un original ou une reproduction ?",
         "L'application n'authentifie pas les œuvres. Notre test gratuit et nos guides montrent quoi regarder "
         "(trame de points, relief des coups de pinceau, numéros de tirage), mais seul l'examen d'un expert peut "
         "confirmer un original."),
        ("Puis-je poser des questions sur le tableau ?",
         "Oui. Après la première réponse, vous pouvez taper d'autres questions dans le chat, par exemple sur la "
         "symbolique, la technique ou d'autres œuvres du même artiste."),
        ("Quelles langues l'application prend-elle en charge ?",
         "L'interface est disponible en français, anglais, turc, allemand, espagnol, portugais, italien, japonais "
         "et d'autres langues."),
        ("Painting Identifier est-elle gratuite ?",
         "L'application se télécharge gratuitement sur iPhone et Android. Certaines fonctions nécessitent un "
         "abonnement Premium ; consultez l'App Store ou Google Play pour les offres actuelles."),
    ],
    cta_h2="Sachez ce que vous regardez",
    cta_p=("Photographiez un tableau et obtenez en quelques secondes l'artiste, la date, la technique et "
           "l'histoire, puis posez toutes vos questions."),
    footer_app="L'application",
    footer_k1="Techniques",
    footer_more="Plus",
    footer_legal="Mentions légales",
    privacy="Politique de confidentialité",
    terms="Conditions d'utilisation",
    copyright="Painting Identifier",
    sticky="Identifier un tableau",
    home="Accueil",
    related="Guides associés",
    updated="Mis à jour",
    inline_cta="Un tableau devant vous ? Photographiez-le avec Painting Identifier et posez vos questions.",
    back="Retour",
    example="Vrai écran de l'application Painting Identifier",
    facts="En bref",
    credit="Photo",
    hub=dict(
        k1=("Techniques de peinture : reconnaître la technique d'un tableau",
            "Distinguer huile, acrylique, aquarelle, gouache, tempera, fresque, pastel et encre par la surface, la "
            "brillance, la texture, les craquelures et le support.",
            "Les techniques de peinture et comment les reconnaître",
            "Chaque technique laisse des empreintes : la façon dont la lumière accroche la surface, dont la "
            "peinture s'accumule, dont elle craquelle et le support sur lequel elle a été posée. Ces guides "
            "montrent quoi regarder, quelles techniques se confondent facilement et comment vérifier sans rien abîmer."),
        k2=("Mon tableau est-il un original ? Vérifications à la maison",
            "Original ou reproduction, giclée ou peint à la main, âge, signature et indices du dos : des "
            "vérifications concrètes à faire avant de consulter un expert en art.",
            "Est-ce un original ? Identifier le tableau que vous possédez",
            "Un tableau trouvé au grenier, hérité ou acheté en brocante ? Commencez ici. Ces guides vous font "
            "parcourir les indices matériels de la face, des bords et du dos, expliquent ce qu'ils prouvent ou non, "
            "et vous disent quand faire appel à un professionnel."),
        k3=("Guides : identifier, rechercher et documenter un tableau",
            "Guides pas à pas pour identifier un tableau par l'image ou par description, œuvres non signées, état, "
            "photographie, estimation et recherche de provenance.",
            "Guides pour identifier et documenter un tableau",
            "De la recherche d'image inversée à un dossier de provenance complet, ces guides couvrent la partie "
            "recherche : comment retrouver un tableau, le documenter correctement et travailler avec experts et "
            "restaurateurs."),
    ),
    t1=dict(
        title="Original ou reproduction ? Test gratuit en 8 questions",
        desc="Peint à la main ou reproduction ? Répondez à 8 questions sur la texture, les points, les bords, le numéro et le dos pour voir où vont les indices.",
        h1="Original ou reproduction ? Un test en 8 questions",
        intro=("Regardez le tableau sous une bonne lumière, avec une loupe ou le zoom de votre téléphone si "
               "possible, et répondez honnêtement à chaque question. Choisissez « Je ne sais pas » si vous ne "
               "pouvez pas trancher : cette réponse ne compte ni pour ni contre."),
        yes="Oui",
        no="Non",
        unsure="Je ne sais pas",
        btn="Vérifier",
        result="Résultat",
        qs=[
            ("texture", "En éclairant la surface de côté, voyez-vous des coups de pinceau en relief, des crêtes "
             "ou des empâtements de peinture ?", 2),
            ("dots", "À la loupe, voyez-vous une trame régulière de minuscules points de couleur (comme une photo "
             "de magazine) au lieu de touches continues ?", -2),
            ("edges", "La peinture se prolonge-t-elle sur les bords de la toile, avec des touches irrégulières là "
             "où elle passe sur le châssis ?", 1),
            ("uniform", "Toute la surface est-elle parfaitement plate, avec exactement la même brillance partout, "
             "même là où l'image montre des touches épaisses ?", -1),
            ("signature", "La signature est-elle tracée à la peinture, posée sur la surface, plutôt qu'imprimée à "
             "plat dans l'image ?", 1),
            ("edition", "Voyez-vous un numéro comme 25/200, le mot « giclée », « print » ou le tampon d'un "
             "éditeur sur la face, la marge ou le dos ?", -2),
            ("back", "Le dos montre-t-il une toile ou un bois vieillis, d'anciennes étiquettes, des inscriptions "
             "manuscrites ou l'usure d'un châssis ou d'un cadre ?", 1),
            ("paper", "L'image est-elle sur papier ou carton fin, entourée d'une marge blanche imprimée, propre et "
             "non peinte ?", -1),
        ],
        levels=[
            (-11, "Probablement une impression ou une reproduction",
             "Plusieurs indices désignent une image imprimée : trame de points, numéro de tirage, surface plate et "
             "uniforme ou marge imprimée. Elle peut avoir été rehaussée de coups de pinceau, et une estampe "
             "originale (eau-forte, lithographie, sérigraphie) peut avoir sa propre valeur. Un test n'est pas une "
             "authentification ; si l'œuvre compte pour vous, montrez-la à un expert qualifié."),
            (-1, "Incertain : regardez de plus près",
             "Les indices sont contradictoires ou vous avez hésité sur plusieurs points. Examinez la surface à la "
             "loupe et en lumière rasante, regardez le dos et lisez notre guide original ou reproduction. Un test "
             "n'est pas une authentification ; un expert ou un restaurateur peut l'examiner correctement."),
            (3, "Indices d'un tableau original",
             "Les réponses indiquent une peinture appliquée à la main : vraie texture, bords peints, signature "
             "peinte et dos vieilli. Cela suggère une œuvre faite à la main, mais ne dit ni qui l'a peinte, ni "
             "quand, ni ce qu'elle vaut. Un test n'est pas une authentification ; pour l'attribution et la valeur, "
             "consultez un expert qualifié."),
        ],
        body="""<h2>Comment fonctionne le test</h2>
<p>Chaque réponse ajoute ou retire des points. Les signes d'une peinture appliquée à la main, comme des coups de pinceau en relief, une peinture qui couvre les bords de la toile, une signature posée sur la surface et un dos vieilli, font monter le score. Les signes d'un procédé d'impression, comme une trame régulière de points, un numéro de tirage, une surface parfaitement uniforme ou une marge blanche imprimée, le font baisser. « Je ne sais pas » ne compte pas : le résultat ne reflète que ce que vous avez réellement pu voir.</p>
<h2>Comment examiner la surface</h2>
<p>Décrochez le tableau si vous pouvez le faire sans risque et placez-le près d'une fenêtre ou sous une seule lampe. Tenez une lampe torche ou la lumière de votre téléphone presque à plat contre la surface. Cette <b>lumière rasante</b> projette une ombre derrière chaque relief de peinture. Une huile ou une acrylique peinte à la main montre en général une texture irrégulière qui suit les formes de l'image. Une reproduction est plate, ou présente une texture sans rapport avec l'image, comme le grain de la toile imprimé dans l'image ou un gel transparent appliqué en tourbillons aléatoires.</p>
<p>Prenez ensuite une loupe, une loupe de bijoutier ou le mode macro de votre téléphone. Les lithographies offset et les impressions de type magazine sont faites de minuscules points disposés en rosettes. Les impressions jet d'encre et les giclées montrent une fine pulvérisation de points irréguliers, surtout visible dans les zones claires et les ciels. La peinture, à l'inverse, montre des touches continues, des couleurs mêlées dans une même touche, et parfois des poils de pinceau ou de la poussière pris dans la couche.</p>
<h2>Pourquoi le dos compte</h2>
<p>Le dos d'un tableau est souvent plus difficile à falsifier que la face. Une toile ancienne fonce et devient cassante, les châssis en bois se rétractent et se marquent, et les étiquettes d'encadreurs, de marchands et d'expositions s'accumulent au fil des ans. Une toile blanche tissée à la machine sur un châssis neuf agrafé au dos n'exclut pas un original, mais rend un tableau ancien peu probable. Notre guide sur le dos d'un tableau explique les étiquettes et tampons courants.</p>
<h2>Cas difficiles</h2>
<ul>
<li><b>Reproductions rehaussées à la main :</b> une toile imprimée sur laquelle on a ajouté des coups de pinceau. Cherchez une texture qui ignore l'image et des points visibles dans les zones lisses.</li>
<li><b>Oléographies :</b> chromolithographies du XIXe siècle vernies et gaufrées pour imiter la peinture à l'huile. Le grain de toile est pressé dans le papier et les points apparaissent à la loupe.</li>
<li><b>Estampes originales :</b> eaux-fortes, gravures sur bois, lithographies et sérigraphies réalisées par l'artiste ou avec lui sont des originaux à part entière, même numérotées.</li>
<li><b>Copies :</b> une copie peinte à la main d'un tableau célèbre réussit le test de la texture, mais n'est toujours pas l'original.</li>
</ul>
<p>Utilisez le résultat pour savoir où regarder ensuite, pas comme un verdict. Si le tableau peut être important, un expert qualifié ou un restaurateur de peintures peut confirmer de quoi il s'agit.</p>""",
        faq=[
            ("Une reproduction peut-elle avoir le relief des coups de pinceau ?",
             "Oui. Beaucoup de reproductions sur toile sont enduites de gel transparent ou d'acrylique pour imiter "
             "l'empâtement, et certaines sont rehaussées de vraie peinture. Vérifiez si la texture suit l'image et "
             "cherchez des points dans les zones lisses."),
            ("Une estampe numérotée est-elle sans valeur ?",
             "Pas forcément. Une estampe originale réalisée par l'artiste, ou un tirage limité signé par un artiste "
             "recherché, peut avoir de la valeur. Les reproductions décoratives de masse en ont généralement peu "
             "à la revente."),
            ("Un score élevé prouve-t-il que mon tableau est authentique ?",
             "Non. Il suggère que la peinture a été appliquée à la main, mais pas qui l'a peinte ni quand. "
             "L'attribution et l'authenticité exigent l'examen d'un expert."),
        ],
    ),
    t2=dict(
        title="Identifier la technique : huile, acrylique, aquarelle, gouache ?",
        desc="Avec quoi votre tableau est-il peint ? Répondez à 5 questions sur le support, la brillance, la texture, les couleurs et les craquelures du tableau.",
        h1="Identifier la technique : avec quoi ce tableau est-il peint ?",
        intro=("Regardez le tableau à la lumière du jour et sous un angle rasant, puis choisissez la réponse qui "
               "correspond le mieux. Chaque réponse désigne une technique, et celle qui obtient le plus de points "
               "est la plus probable."),
        btn="Trouver la technique",
        result="Le plus probable",
        read="Lire le guide",
        retake="Recommencer",
        qs=[
            ("surface", "Sur quoi est-il peint ?", [
                ("Une toile tendue sur un châssis en bois", "oil-painting"),
                ("Un panneau de bois rigide avec un apprêt blanc lisse, parfois avec de la feuille d'or", "tempera"),
                ("Du papier, souvent un peu texturé, peut-être gondolé", "watercolor"),
                ("Un mur enduit ou un morceau d'enduit détaché d'un mur", "fresco"),
            ]),
            ("sheen", "Comment la surface accroche-t-elle la lumière ?", [
                ("Brillance profonde et riche ou satinée, comme un bois verni", "oil-painting"),
                ("Un satiné régulier, légèrement plastique", "acrylic-painting"),
                ("Complètement mat et velouté, comme une affiche", "gouache"),
                ("Poudreux, sans aucun brillant", "pastel"),
            ]),
            ("texture", "À quoi ressemble la peinture de près ?", [
                ("Touches épaisses et onctueuses, aux crêtes douces qui gardent la trace du pinceau", "oil-painting"),
                ("Touches épaisses aux arêtes nettes, caoutchouteuses, comme figées très vite", "acrylic-painting"),
                ("Fine et transparente : le papier transparaît à travers la couleur", "watercolor"),
                ("Traits et lavis noirs ou gris, du trait net à la brume légère", "ink-painting"),
            ]),
            ("color", "Comment se comportent les couleurs ?", [
                ("Une profondeur lumineuse, comme si la lumière traversait plusieurs couches", "oil-painting"),
                ("Des aplats opaques, avec des couleurs claires posées nettement sur le foncé", "gouache"),
                ("Des lavis doux, des auréoles et des bords là où la couleur humide s'est étalée", "watercolor"),
                ("Des traits de couleur pure qui ressemblent à de la craie et pourraient s'estomper", "pastel"),
            ]),
            ("age", "Y a-t-il des craquelures ou des signes d'âge ?", [
                ("Un fin réseau de craquelures sur toute la surface", "oil-painting"),
                ("De minuscules hachures et de fines craquelures sur un vieux panneau de bois", "tempera"),
                ("Aucune craquelure, couleurs vives et fraîches, plutôt moderne", "acrylic-painting"),
                ("Des manques d'enduit, des taches ou des raccords entre sections de mur", "fresco"),
            ]),
        ],
        body="""<h2>Comment fonctionne l'outil</h2>
<p>Toute technique picturale n'est qu'un pigment tenu par un liant, et c'est le liant qui décide de l'aspect de la peinture et de son vieillissement. L'huile siccative donne profondeur et brillance ; le polymère acrylique sèche vite en un film plastique souple ; la gomme arabique garde l'aquarelle transparente et la gouache mate ; le jaune d'œuf fait sécher la tempera rapidement en touches fines ; la chaux fixe les pigments de la fresque dans le mur ; le pastel n'a presque pas de liant ; et la peinture à l'encre repose sur du noir de fumée ou des pigments dans l'eau et la colle. Vos réponses désignent la technique dont le comportement typique correspond le mieux à ce que vous voyez.</p>
<h2>Conseils pour mieux répondre</h2>
<ul>
<li><b>Utilisez la lumière rasante.</b> Une lumière basse et latérale révèle empâtements, traces de pinceau et craquelures invisibles de face.</li>
<li><b>Regardez les bords.</b> Les côtés d'une toile ou les marges d'une feuille montrent souvent la peinture plus franchement que le centre, sans vernis ni encadrement.</li>
<li><b>Ignorez le verre.</b> Les œuvres sur papier sont en général encadrées sous verre, ce qui les fait paraître plus brillantes. Jugez la brillance uniquement sur une surface non vitrée.</li>
<li><b>Ne testez pas avec de l'eau ou des solvants.</b> Frotter un coin avec un chiffon humide peut dissoudre la gouache, estomper le pastel ou soulever un vernis. Laissez les tests de solvant à un restaurateur.</li>
</ul>
<h2>Confusions fréquentes</h2>
<p>L'huile et l'acrylique sont le couple le plus souvent confondu, surtout dans les œuvres modernes. La peinture acrylique est vendue aux artistes depuis les années 1950 : un tableau daté avec certitude d'avant cette époque ne peut pas être une acrylique. L'aquarelle et la gouache sont toutes deux à l'eau et souvent employées ensemble sur la même feuille ; la transparence fait la différence. Les vieux panneaux à la tempera vernis peuvent ressembler à de l'huile, et beaucoup de tableaux des XVe et XVIe siècles associent les deux. Les techniques mixtes sont courantes : considérez le résultat comme la technique principale la plus probable, pas la seule.</p>
<p>Si vous avez une photo de l'œuvre, Painting Identifier peut aussi suggérer la technique avec l'artiste, la date et la période, et vous pouvez poser une question sur la manière dont elle a été peinte. Dans tous les cas, prenez le résultat comme point de départ : un restaurateur de peintures peut confirmer la technique à la loupe, sous UV et, si besoin, par analyse scientifique.</p>""",
        faq=[
            ("Un tableau peut-il associer plusieurs techniques ?",
             "Oui. Aquarelle rehaussée de gouache, sous-couche à la tempera avec glacis à l'huile, pastel sur "
             "gouache : tout cela est courant. Le quiz indique la technique qui correspond le mieux à l'aspect général."),
            ("Comment distinguer huile et acrylique sans abîmer le tableau ?",
             "Observez la brillance, la texture et les bords, vérifiez la date et le dos de la toile, et comparez avec "
             "notre guide huile ou acrylique. Évitez les tests au solvant ; un restaurateur peut les faire sans risque."),
            ("Pourquoi la technique est-elle importante ?",
             "Elle aide à dater l'œuvre, guide la façon de la nettoyer, de l'encadrer et de la conserver, et c'est "
             "l'une des premières choses qu'un expert ou un restaurateur voudra savoir."),
        ],
    ),
    disclaimer=("L'identification sur ce site et dans l'application est informative. Pour la valeur, "
                "l'authenticité ou la restauration d'un tableau, consultez un expert ou un restaurateur qualifié."),
    not_found=("Page introuvable",
               "La page que vous cherchez n'existe pas ou a été déplacée. Essayez les techniques de peinture, le "
               "test original ou reproduction ou nos guides."),
)
