# Página de inicio en español, textos de interfaz y las dos herramientas (test original o copia, buscador de técnica).
# Solo datos de la ficha de la tienda y capturas reales de la app. Sin valoraciones, precios, cifras de usuarios ni de precisión.

HOME = dict(
    name="Español",
    locale="es_ES",
    badge="es-es",
    hubs=dict(k1="/es/tecnicas-de-pintura/", k2="/es/es-original/", k3="/es/guias/",
              t1="/es/original-o-copia/", t2="/es/identificar-tecnica/"),
    title="Painting Identifier: identificar un cuadro con una foto",
    desc=("Fotografía un cuadro y descubre su autor, fecha, técnica, periodo y dónde está hoy. Guías gratis: "
          "original o copia, firmas, antigüedad y técnicas de pintura."),
    nav=dict(k1="Técnicas de pintura", k2="¿Es original?", k3="Guías", t1="¿Original o copia?", get="Descargar la app"),
    eyebrow="Identificador de cuadros con IA para iPhone y Android",
    h1="Identifica cualquier cuadro con una foto",
    sub=("Apunta la cámara a un cuadro en un museo, una galería, un libro o la pared de tu casa. Painting Identifier "
         "te dice quién lo pintó, cuándo, con qué técnica y en qué periodo, dónde está hoy y la historia que hay "
         "detrás, y después te deja hacer más preguntas en un chat."),
    compat="Gratis en iPhone y Android · iOS 17.5+ · Suscripción Premium",
    qr="Escanea para descargar la app",
    ex_h2="Respuestas reales de la app",
    ex_lead=("Estas son pantallas reales de Painting Identifier: una foto, y la app responde con el artista, la fecha, "
             "la técnica, el lugar, el periodo, la ubicación actual y la historia de la obra."),
    ex=[(1, "El grito"), (2, "Napoleón cruzando los Alpes"), (4, "La torre de Babel")],
    k1_h2="Cómo reconocer las técnicas de pintura",
    k1_lead=("El óleo, el acrílico, la acuarela, el gouache, el temple, el fresco, el pastel y la tinta dejan pistas "
             "visibles. Aprende qué mirar en la superficie, los cantos y el reverso."),
    k2_h2="¿Tu cuadro es original?",
    k2_lead=("Original o lámina, qué antigüedad tiene, de quién es la firma y qué significan las etiquetas del "
             "reverso: comprobaciones prácticas que puedes hacer en casa antes de llamar a un experto."),
    k3_h2="Guías para identificar e investigar un cuadro",
    tools_h2="Herramientas gratuitas",
    t1_h2="¿Original o copia? Haz el test de 8 preguntas",
    t1_p=("Responde ocho preguntas rápidas sobre la textura, los cantos, los puntos, la numeración y el reverso de la "
          "obra, y descubre si las pistas apuntan a un original pintado a mano o a una reproducción."),
    t1_btn="Empezar el test",
    t2_h2="¿Qué técnica es? Prueba el buscador de técnica",
    t2_p=("Cinco preguntas sobre el soporte, el brillo, la textura, el color y las grietas te indican si tienes "
          "delante un óleo, un acrílico, una acuarela, un gouache, un temple, un fresco, un pastel o una tinta."),
    t2_btn="Descubrir la técnica",
    how_h2="Cómo funciona",
    steps=[
        ("Haz o sube una foto", "Fotografía el cuadro de frente o elige una imagen de tu galería. Funciona con "
         "cuadros de museos, galerías, libros y de tu propia casa."),
        ("Lee la respuesta", "La app responde en un chat con el artista, la fecha, la técnica, el lugar, el "
         "periodo, dónde está hoy el cuadro y su historia."),
        ("Haz más preguntas", "¿Quieres saber más del estilo, el simbolismo o la vida del artista? Escribe tu "
         "pregunta y sigue la conversación."),
    ],
    features_h2="Qué obtienes",
    features=[
        ("Artista y fecha", "Quién lo pintó y cuándo, con el periodo y el movimiento artístico al que pertenece."),
        ("Técnica y lugar", "Óleo sobre lienzo, temple sobre tabla o fresco, y dónde se realizó la obra."),
        ("Dónde está hoy", "La situación actual del cuadro, como el museo o la colección que lo conserva."),
        ("La historia detrás", "La historia del cuadro, su encargo y su significado, explicados con palabras sencillas."),
        ("Preguntas en el chat", "Pregunta por el estilo, los detalles, los símbolos u otras obras del artista en el mismo chat."),
        ("En tu idioma", "La app está traducida al español, inglés, turco, alemán, francés, portugués, italiano, "
         "japonés y más."),
    ],
    shots_alt=[
        "Painting Identifier respondiendo sobre El grito de Edvard Munch: artista, fecha, técnica, lugar e historia",
        "Painting Identifier respondiendo sobre Napoleón cruzando los Alpes de Jacques-Louis David",
        "Painting Identifier respondiendo sobre La torre de Babel de Pieter Bruegel el Viejo",
    ],
    faq_h2="Preguntas frecuentes",
    faq=[
        ("¿Cómo identifico un cuadro a partir de una foto?",
         "Abre Painting Identifier, haz una foto del cuadro o sube una de tu galería, y la app responde con el "
         "artista, la fecha, la técnica, el periodo, dónde está hoy y su historia. Fotografía de frente, con luz "
         "uniforme y con todo el cuadro dentro del encuadre."),
        ("¿Funciona con cuadros de casa, no solo con obras famosas?",
         "Sí, puedes fotografiar cualquier cuadro, incluido el de tu pared o uno de un libro. Las obras conocidas "
         "son las más fáciles de nombrar; con un cuadro desconocido o sin firma, la app describe el estilo, el "
         "periodo y la técnica probables, lo que te da un punto de partida para seguir investigando."),
        ("¿Puede la app decirme cuánto vale mi cuadro?",
         "No. Painting Identifier identifica y explica cuadros; no los tasa ni los autentica. Para una tasación, "
         "consulta a un tasador cualificado e independiente o a una casa de subastas de prestigio."),
        ("¿Puede decirme si mi cuadro es original o una lámina?",
         "La app no autentica obras de arte. Nuestro test gratuito de original o copia y nuestras guías te enseñan "
         "qué mirar, como tramas de puntos, textura de pincelada y números de edición, pero solo el examen de un "
         "experto puede confirmar un original."),
        ("¿Puedo hacer preguntas sobre el cuadro?",
         "Sí. Tras la primera respuesta puedes escribir más preguntas en el chat, por ejemplo sobre el simbolismo, "
         "la técnica u otras obras del mismo artista."),
        ("¿En qué idiomas está la app?",
         "La interfaz de la app está disponible en español, inglés, turco, alemán, francés, portugués, italiano, "
         "japonés y más."),
        ("¿Painting Identifier es gratis?",
         "La app se descarga gratis en iPhone y Android. Algunas funciones requieren una suscripción Premium; "
         "consulta la ficha de App Store o Google Play para ver las opciones actuales."),
    ],
    cta_h2="Descubre qué estás mirando",
    cta_p="Fotografía un cuadro y obtén su artista, fecha, técnica e historia en segundos, y pregunta lo que quieras.",
    footer_app="La app",
    footer_k1="Técnicas",
    footer_more="Más",
    footer_legal="Legal",
    privacy="Política de privacidad",
    terms="Condiciones de uso",
    copyright="Painting Identifier",
    sticky="Identificar un cuadro",
    home="Inicio",
    related="Guías relacionadas",
    updated="Actualizado",
    inline_cta="¿Tienes un cuadro delante? Fotografíalo con Painting Identifier y haz todas las preguntas que quieras.",
    back="Volver",
    example="Pantalla real de la app Painting Identifier",
    facts="De un vistazo",
    credit="Foto",
    hub=dict(
        k1=("Técnicas de pintura: cómo identificar la técnica",
            "Cómo distinguir óleo, acrílico, acuarela, gouache, temple, fresco, pastel y tinta por la superficie, "
            "el brillo, la textura y las grietas, con ejemplos.",
            "Técnicas de pintura y cómo reconocerlas",
            "Cada técnica deja huellas: cómo se posa la luz en la superficie, cómo se acumula la pintura, cómo se "
            "agrieta y sobre qué se pintó. Estas guías te enseñan qué mirar, qué técnicas se confunden con "
            "facilidad y cómo comprobarlo sin dañar nada."),
        k2=("¿Mi cuadro es original? Comprobaciones en casa",
            "Original o lámina, giclée o pintado a mano, qué antigüedad tiene, de quién es la firma y qué dice el "
            "reverso: comprobaciones prácticas antes de ir a un experto.",
            "¿Es original? Identifica el cuadro que tienes",
            "¿Has encontrado un cuadro en el desván, lo has heredado o lo has comprado en un rastro? Empieza aquí. "
            "Estas guías te acompañan por las pruebas físicas del anverso, los cantos y el reverso, explican qué "
            "pueden demostrar y qué no, y te dicen cuándo llamar a un profesional."),
        k3=("Guías: identificar, investigar y documentar un cuadro",
            "Guías paso a paso para identificar un cuadro por imagen o descripción, obras sin firma, estado de "
            "conservación, fotografía, tasación y procedencia.",
            "Guías para identificar e investigar cuadros",
            "De una búsqueda rápida por imagen a un expediente completo de procedencia, estas guías cubren la parte "
            "de investigación: cómo encontrar un cuadro, cómo documentarlo bien y cómo trabajar con tasadores y "
            "restauradores."),
    ),
    t1=dict(
        title="¿Original o copia? Test gratis de 8 preguntas",
        desc=("¿Tu cuadro está pintado a mano o es una reproducción? Responde 8 preguntas sobre textura, puntos, "
              "cantos, numeración y reverso y mira adónde apuntan."),
        h1="¿Original o copia? Test de 8 preguntas",
        intro=("Mira el cuadro con buena luz, con una lupa o el zoom del móvil si tienes, y responde cada pregunta "
               "con sinceridad. Elige «No estoy seguro» cuando no puedas saberlo; no suma ni resta."),
        yes="Sí",
        no="No",
        unsure="No estoy seguro",
        btn="Comprobar",
        result="Resultado",
        qs=[
            ("texture", "Si iluminas la superficie de lado, ¿ves pinceladas en relieve, crestas o grumos de "
             "pintura?", 2),
            ("dots", "Con lupa, ¿ves una trama regular de puntitos de color (como en la foto de una revista) en "
             "lugar de trazos continuos?", -2),
            ("edges", "¿La pintura continúa por los cantos del lienzo, con pinceladas irregulares donde rodea el "
             "bastidor?", 1),
            ("uniform", "¿Toda la superficie es perfectamente plana, con exactamente el mismo brillo en todas "
             "partes, incluso donde la imagen muestra pinceladas gruesas?", -1),
            ("signature", "¿La firma está hecha con pintura que queda por encima de la superficie, y no impresa "
             "plana dentro de la imagen?", 1),
            ("edition", "¿Hay un número como 25/200, la palabra «giclée», «impresión» o el sello de un editor en el "
             "anverso, el margen o el reverso?", -2),
            ("back", "¿El reverso muestra lienzo o madera envejecidos, etiquetas antiguas, inscripciones a mano o "
             "marcas de un bastidor o marco?", 1),
            ("paper", "¿La imagen está sobre papel o cartón fino con un borde blanco limpio, sin pintar, impreso "
             "alrededor?", -1),
        ],
        levels=[
            (-11, "Probablemente una lámina o reproducción",
             "Varias pistas apuntan a una imagen impresa: tramas de puntos, números de edición, una superficie plana "
             "y uniforme o un borde impreso. Aun así puede tener retoques a mano, y un grabado original (aguafuerte, "
             "litografía, serigrafía) puede tener valor propio. Un test no es una autenticación; si la obra te "
             "importa, enséñasela a un tasador cualificado."),
            (-1, "Dudoso: mira con más atención",
             "Las pruebas son mixtas o no estabas seguro en varios puntos. Revisa la superficie con lupa y con luz "
             "rasante, examina el reverso y lee nuestra guía para distinguir un original de una lámina. Un test no "
             "es una autenticación; un tasador o restaurador puede examinarlo como es debido."),
            (3, "Señales de un cuadro original",
             "Las respuestas apuntan a pintura aplicada a mano: textura real, cantos pintados, firma pintada y un "
             "reverso envejecido. Eso sugiere un cuadro hecho a mano, pero no quién lo hizo, cuándo ni cuánto vale. "
             "Un test no es una autenticación; para atribución y valor, consulta a un tasador cualificado."),
        ],
        body="""<h2>Cómo funciona el test</h2>
<p>Cada respuesta suma o resta puntos. Las señales de pintura aplicada a mano, como pinceladas en relieve, pintura que rodea los cantos del lienzo, una firma por encima de la superficie y un reverso envejecido, suben la puntuación. Las señales de un proceso de impresión, como una trama regular de puntos, un número de edición, una superficie perfectamente uniforme o un borde blanco impreso, la bajan. Responder «No estoy seguro» no puntúa, así que el resultado solo refleja lo que de verdad has podido ver.</p>
<h2>Cómo mirar la superficie</h2>
<p>Descuelga el cuadro si puedes hacerlo con seguridad y ponlo cerca de una ventana o bajo una sola lámpara. Sostén una linterna o la luz del móvil casi pegada a la superficie. Esta <b>luz rasante</b> proyecta sombras detrás de cada cresta de pintura. Un óleo o acrílico pintado a mano suele mostrar una textura irregular que sigue las formas del cuadro. Una lámina es plana, o muestra una textura que no casa con la imagen, como la trama del lienzo impresa en la imagen o un gel transparente aplicado en remolinos al azar.</p>
<p>Después usa una lupa, una lupa de joyero o el modo macro del móvil. Las litografías offset y las impresiones tipo revista están hechas de puntitos dispuestos en rosetas. Las impresiones de chorro de tinta y giclée muestran una pulverización fina y aleatoria de puntos, más visible en las zonas claras y los cielos. La pintura, en cambio, muestra trazos continuos, colores mezclados dentro de un mismo trazo y, a veces, pelos de pincel o polvo atrapados en la capa.</p>
<h2>Por qué importa el reverso</h2>
<p>El reverso de un cuadro suele ser más difícil de falsificar que el anverso. El lienzo viejo se oscurece y se vuelve quebradizo, los bastidores de madera merman y acumulan marcas, y con los años se suman etiquetas de enmarcadores, marchantes y exposiciones. Un lienzo blanco brillante, tejido a máquina, sobre un bastidor nuevo grapado por detrás no descarta un original, pero sí hace improbable que sea un cuadro antiguo. Nuestra guía sobre el reverso del cuadro explica qué significan las etiquetas y sellos más comunes.</p>
<h2>Casos difíciles</h2>
<ul>
<li><b>Láminas retocadas a mano:</b> un lienzo impreso con pinceladas añadidas encima. Busca una textura que ignora la imagen de debajo y puntos visibles en las zonas lisas.</li>
<li><b>Oleografías:</b> litografías en color del siglo XIX barnizadas y gofradas para imitar óleos. La textura de lienzo está prensada en el papel, y con lupa se ven puntos.</li>
<li><b>Grabados originales:</b> aguafuertes, xilografías, litografías y serigrafías hechos por el artista o con él son originales por derecho propio, aunque estén numerados.</li>
<li><b>Copias:</b> una copia pintada a mano de un cuadro famoso pasa la prueba de la textura, pero sigue sin ser el original.</li>
</ul>
<p>Usa el resultado como guía de dónde mirar después, no como un veredicto. Si el cuadro puede ser importante, un tasador cualificado o un restaurador de pintura pueden confirmar qué es.</p>""",
        faq=[
            ("¿Una lámina puede tener textura de pincelada?",
             "Sí. Muchas reproducciones sobre lienzo se cubren con gel transparente o acrílico para imitar el "
             "empaste, y algunas se retocan a mano con pintura real. Comprueba si la textura sigue la imagen y "
             "busca puntos en las zonas lisas."),
            ("¿Un grabado numerado no vale nada?",
             "No necesariamente. Un grabado original hecho por el artista, o una edición limitada firmada por un "
             "artista cotizado, puede tener valor. Las reproducciones decorativas fabricadas en masa suelen tener "
             "poco valor de reventa."),
            ("¿Una puntuación alta demuestra que mi cuadro es auténtico?",
             "No. Sugiere que la pintura se aplicó a mano, pero no quién lo pintó ni cuándo. La atribución y la "
             "autenticidad requieren el examen de un experto."),
        ],
    ),
    t2=dict(
        title="Buscador de técnica: ¿óleo, acrílico, acuarela o gouache?",
        desc=("¿No sabes con qué está pintado tu cuadro? Responde 5 preguntas sobre soporte, brillo, textura, "
              "color y grietas y descubre la técnica de pintura más probable."),
        h1="Buscador de técnica: ¿con qué está pintado este cuadro?",
        intro=("Mira el cuadro con luz de día y desde un ángulo bajo, y elige la respuesta que mejor encaje. Cada "
               "respuesta apunta a una técnica, y la que suma más puntos es la coincidencia más probable."),
        btn="Descubrir la técnica",
        result="Lo más probable",
        read="Leer la guía",
        retake="Empezar de nuevo",
        qs=[
            ("surface", "¿Sobre qué está pintado?", [
                ("Lienzo tensado sobre un bastidor de madera", "oil-painting"),
                ("Una tabla de madera rígida con una preparación blanca lisa, a veces con pan de oro", "tempera"),
                ("Papel, a menudo con algo de textura, quizá ondulado", "watercolor"),
                ("Una pared enlucida o un trozo de enlucido arrancado de un muro", "fresco"),
            ]),
            ("sheen", "¿Cómo refleja la luz la superficie?", [
                ("Brillo intenso y profundo o satinado, como la madera barnizada", "oil-painting"),
                ("Un satinado uniforme, algo plástico", "acrylic-painting"),
                ("Totalmente mate y aterciopelado, como un cartel", "gouache"),
                ("Polvoriento, sin ningún brillo", "pastel"),
            ]),
            ("texture", "¿Cómo es la pintura vista de cerca?", [
                ("Trazos gruesos y mantecosos con crestas suaves que conservan las marcas del pincel", "oil-painting"),
                ("Trazos gruesos de bordes nítidos y gomosos, como si hubieran fraguado muy rápido", "acrylic-painting"),
                ("Fina y transparente: el papel se ve a través del color", "watercolor"),
                ("Líneas y aguadas negras o grises, desde trazos nítidos hasta una bruma suave", "ink-painting"),
            ]),
            ("color", "¿Cómo se comportan los colores?", [
                ("Profundidad luminosa, como si la luz atravesara varias capas", "oil-painting"),
                ("Zonas planas y opacas, con colores claros pintados limpiamente sobre oscuros", "gouache"),
                ("Aguadas suaves, manchas y bordes donde el color húmedo se extendió", "watercolor"),
                ("Trazos de color puro que parecen tiza y podrían emborronarse", "pastel"),
            ]),
            ("age", "¿Hay grietas o señales de antigüedad?", [
                ("Una fina red de grietas por toda la superficie", "oil-painting"),
                ("Diminutos trazos rayados y grietas finas sobre una tabla antigua", "tempera"),
                ("Ninguna grieta, colores vivos y frescos, parece bastante moderno", "acrylic-painting"),
                ("Zonas de enlucido perdido, manchas o costuras donde se unen secciones del muro", "fresco"),
            ]),
        ],
        body="""<h2>Cómo funciona el buscador de técnica</h2>
<p>Toda técnica pictórica es simplemente pigmento unido por un aglutinante, y el aglutinante decide cómo se ve y cómo envejece la pintura. El aceite secante da profundidad y brillo; el polímero acrílico seca rápido formando una película plástica flexible; la goma arábiga mantiene transparente la acuarela y mate el gouache; la yema de huevo hace que el temple seque deprisa en trazos finos; el enlucido de cal fija los pigmentos del fresco en el muro; el pastel casi no lleva aglutinante; y la pintura a tinta se basa en hollín o pigmento en agua y cola. Tus respuestas apuntan a la técnica cuyo comportamiento típico encaja mejor con lo que ves.</p>
<h2>Consejos para responder mejor</h2>
<ul>
<li><b>Usa luz rasante.</b> La luz lateral baja muestra empastes, marcas de pincel y grietas que de frente no se ven.</li>
<li><b>Mira los bordes.</b> Los laterales de un lienzo o los márgenes de una hoja suelen mostrar la pintura con más sinceridad que el centro, sin barniz ni marco.</li>
<li><b>Olvida el cristal.</b> Las obras sobre papel suelen enmarcarse con cristal, que las hace parecer más brillantes de lo que son. Juzga el brillo solo en la superficie sin cristal.</li>
<li><b>No hagas pruebas con agua ni disolventes.</b> Frotar una esquina con un paño húmedo puede disolver el gouache, emborronar el pastel o levantar un barniz. Deja las pruebas con disolventes a un restaurador.</li>
</ul>
<h2>Confusiones habituales</h2>
<p>El óleo y el acrílico son la pareja que más se confunde, sobre todo en obras modernas. La pintura acrílica se vende a artistas desde los años 50, así que un cuadro fechado con seguridad antes no será acrílico. La acuarela y el gouache son ambos al agua y a menudo se usan juntos en la misma hoja; la transparencia es la diferencia clave. Las tablas antiguas al temple barnizadas pueden parecer óleo, y muchos cuadros de los siglos XV y XVI combinan ambos. La técnica mixta es frecuente, así que toma el resultado como la técnica principal más probable y no como la única.</p>
<p>Si tienes una foto de la obra, Painting Identifier también puede sugerir la técnica junto con el artista, la fecha y el periodo, y puedes hacer una pregunta de seguimiento sobre cómo se pintó. En cualquier caso, usa el resultado como punto de partida: un restaurador de pintura puede confirmar la técnica con lupa, luz ultravioleta y, si hace falta, análisis científicos.</p>""",
        faq=[
            ("¿Un cuadro puede tener más de una técnica?",
             "Sí. Acuarela con toques de gouache, base al temple con veladuras al óleo y pastel sobre gouache son "
             "combinaciones habituales. El test indica la técnica que mejor encaja con el aspecto general."),
            ("¿Cómo distingo óleo de acrílico sin dañar el cuadro?",
             "Fíjate en el brillo, la textura y los cantos, comprueba la fecha y el reverso del lienzo y compáralo "
             "con nuestra guía óleo o acrílico. Evita las pruebas con disolvente; un restaurador puede hacerlas con "
             "seguridad si hace falta."),
            ("¿Por qué importa la técnica?",
             "Ayuda a fechar la obra, orienta cómo debe limpiarse, enmarcarse y guardarse, y es una de las primeras "
             "cosas que querrá saber un tasador o restaurador."),
        ],
    ),
    disclaimer=("La identificación en este sitio y en la app es educativa. Para el valor, la autenticidad o la "
                "restauración de un cuadro, consulta a un tasador o restaurador cualificado."),
    not_found=("Página no encontrada",
               "La página que buscabas no existe o se ha movido. Prueba con las técnicas de pintura, el test "
               "original o copia o nuestras guías."),
)
