# Página inicial em português (Brasil), textos de interface e as duas ferramentas (teste original ou cópia,
# identificador de técnica). Só dados da ficha da loja e capturas reais do app. Sem notas, preços, número de
# usuários nem porcentagens de precisão.

HOME = dict(
    name="Português",
    locale="pt_BR",
    badge="pt-br",
    hubs=dict(k1="/pt/tecnicas-de-pintura/", k2="/pt/e-original/", k3="/pt/guias/",
              t1="/pt/original-ou-copia/", t2="/pt/identificar-tecnica/"),
    title="Painting Identifier: identificar uma pintura por foto",
    desc=("Fotografe um quadro e descubra o artista, a data, a técnica, o período e onde ele está hoje. Guias "
          "grátis: original ou cópia, assinaturas, idade e técnicas."),
    nav=dict(k1="Técnicas de pintura", k2="É original?", k3="Guias", t1="Original ou cópia?", get="Baixar o app"),
    eyebrow="Identificador de pinturas com IA para iPhone e Android",
    h1="Identifique qualquer pintura com uma foto",
    sub=("Aponte a câmera para um quadro num museu, numa galeria, num livro ou na parede da sua casa. O Painting "
         "Identifier diz quem pintou, quando, com que técnica e em que período, onde ele está hoje e a história por "
         "trás dele, e ainda deixa você fazer mais perguntas num chat."),
    compat="Grátis para iPhone e Android · iOS 17.5+ · Assinatura Premium",
    qr="Escaneie para baixar o app",
    ex_h2="Respostas reais do app",
    ex_lead=("Estas são telas reais do Painting Identifier: uma foto, e o app responde com o artista, a data, a "
             "técnica, o local, o período, a localização atual e a história da obra."),
    ex=[(1, "O Grito"), (2, "Napoleão Cruzando os Alpes"), (4, "A Torre de Babel")],
    k1_h2="Como reconhecer as técnicas de pintura",
    k1_lead=("Óleo, acrílica, aquarela, guache, têmpera, afresco, pastel e nanquim deixam pistas visíveis. Aprenda o "
             "que observar na superfície, nas laterais e no verso."),
    k2_h2="Seu quadro é original?",
    k2_lead=("Original ou impressão, qual a idade, de quem é a assinatura e o que significam as etiquetas no verso: "
             "verificações práticas que você pode fazer em casa antes de chamar um especialista."),
    k3_h2="Guias para identificar e pesquisar um quadro",
    tools_h2="Ferramentas grátis",
    t1_h2="Original ou cópia? Faça o teste de 8 perguntas",
    t1_p=("Responda oito perguntas rápidas sobre textura, laterais, pontos, numeração e o verso da obra e veja se as "
          "pistas apontam para um original pintado à mão ou para uma reprodução."),
    t1_btn="Começar o teste",
    t2_h2="Qual é a técnica? Use o identificador de técnica",
    t2_p=("Cinco perguntas sobre suporte, brilho, textura, cor e rachaduras indicam se você está diante de óleo, "
          "acrílica, aquarela, guache, têmpera, afresco, pastel ou nanquim."),
    t2_btn="Descobrir a técnica",
    how_h2="Como funciona",
    steps=[
        ("Tire ou envie uma foto", "Fotografe o quadro de frente ou escolha uma imagem da galeria. Funciona com "
         "quadros em museus, galerias, livros e em casa."),
        ("Leia a resposta", "O app responde num chat com o artista, a data, a técnica, o local, o período, onde o "
         "quadro está hoje e a história dele."),
        ("Faça mais perguntas", "Quer saber do estilo, do simbolismo ou da vida do artista? Digite sua pergunta e "
         "continue a conversa."),
    ],
    features_h2="O que você recebe",
    features=[
        ("Artista e data", "Quem pintou e quando, com o período e o movimento artístico a que a obra pertence."),
        ("Técnica e local", "Óleo sobre tela, têmpera sobre painel ou afresco, e onde a obra foi feita."),
        ("Onde está hoje", "A situação atual do quadro, como o museu ou a coleção que o guarda."),
        ("A história por trás", "A história do quadro, a encomenda e o significado, explicados em linguagem simples."),
        ("Perguntas no chat", "Pergunte sobre o estilo, os detalhes, os símbolos ou outras obras do artista no mesmo chat."),
        ("No seu idioma", "O app está traduzido para português, inglês, turco, alemão, espanhol, francês, italiano, "
         "japonês e outros."),
    ],
    shots_alt=[
        "Painting Identifier respondendo sobre O Grito, de Edvard Munch: artista, data, técnica, local e história",
        "Painting Identifier respondendo sobre Napoleão Cruzando os Alpes, de Jacques-Louis David",
        "Painting Identifier respondendo sobre A Torre de Babel, de Pieter Bruegel, o Velho",
    ],
    faq_h2="Perguntas frequentes",
    faq=[
        ("Como identificar uma pintura por foto?",
         "Abra o Painting Identifier, tire uma foto do quadro ou envie uma da galeria, e o app responde com o "
         "artista, a data, a técnica, o período, onde ele está hoje e a história. Fotografe de frente, com luz "
         "uniforme e com o quadro inteiro no enquadramento."),
        ("Funciona com quadros de casa, e não só com obras famosas?",
         "Sim, você pode fotografar qualquer quadro, inclusive o da sua parede ou de um livro. Obras conhecidas são "
         "as mais fáceis de nomear; para um quadro desconhecido ou sem assinatura, o app descreve o estilo, o "
         "período e a técnica prováveis, o que dá um ponto de partida para continuar a pesquisa."),
        ("O app pode me dizer quanto vale meu quadro?",
         "Não. O Painting Identifier identifica e explica quadros; ele não avalia nem autentica. Para uma avaliação, "
         "procure um avaliador qualificado e independente ou uma casa de leilões de boa reputação."),
        ("Ele diz se meu quadro é original ou impressão?",
         "O app não autentica obras de arte. Nosso teste grátis original ou cópia e nossos guias mostram o que "
         "observar, como padrões de pontos, textura de pinceladas e números de tiragem, mas só o exame de um "
         "especialista pode confirmar um original."),
        ("Posso fazer perguntas sobre o quadro?",
         "Sim. Depois da primeira resposta, você pode digitar mais perguntas no chat, por exemplo sobre o "
         "simbolismo, a técnica ou outras obras do mesmo artista."),
        ("Em quais idiomas o app está disponível?",
         "A interface do app está disponível em português, inglês, turco, alemão, espanhol, francês, italiano, "
         "japonês e outros."),
        ("O Painting Identifier é grátis?",
         "O app pode ser baixado de graça no iPhone e no Android. Alguns recursos exigem uma assinatura Premium; "
         "veja a página na App Store ou no Google Play para as opções atuais."),
    ],
    cta_h2="Saiba o que você está vendo",
    cta_p="Fotografe um quadro e receba o artista, a data, a técnica e a história em segundos, e pergunte o que quiser.",
    footer_app="O app",
    footer_k1="Técnicas",
    footer_more="Mais",
    footer_legal="Jurídico",
    privacy="Política de Privacidade",
    terms="Termos de Uso",
    copyright="Painting Identifier",
    sticky="Identificar um quadro",
    home="Início",
    related="Guias relacionados",
    updated="Atualizado",
    inline_cta="Tem um quadro na sua frente? Fotografe com o Painting Identifier e faça todas as perguntas que quiser.",
    back="Voltar",
    example="Tela real do app Painting Identifier",
    facts="Resumo",
    credit="Foto",
    hub=dict(
        k1=("Técnicas de pintura: como identificar a técnica",
            "Como diferenciar óleo, acrílica, aquarela, guache, têmpera, afresco, pastel e nanquim pela superfície, "
            "brilho, textura e rachaduras, com exemplos.",
            "Técnicas de pintura e como reconhecê-las",
            "Toda técnica deixa impressões digitais: como a luz pousa na superfície, como a tinta se acumula, como "
            "ela racha e sobre o que foi pintada. Estes guias mostram o que observar, quais técnicas se confundem "
            "com facilidade e como verificar sem danificar nada."),
        k2=("Meu quadro é original? Verificações que dá para fazer em casa",
            "Original ou impressão, giclée ou pintado à mão, qual a idade, de quem é a assinatura e o que o verso "
            "revela: verificações práticas antes de ir ao especialista.",
            "É original? Identifique o quadro que você tem",
            "Achou um quadro no sótão, herdou um ou comprou numa feira de antiguidades? Comece por aqui. Estes guias "
            "percorrem as evidências físicas da frente, das laterais e do verso, explicam o que elas podem e não "
            "podem provar e dizem quando chamar um profissional."),
        k3=("Guias: identificar, pesquisar e documentar um quadro",
            "Guias passo a passo para identificar um quadro por imagem ou descrição, obras sem assinatura, estado "
            "de conservação, fotos, avaliação e procedência.",
            "Guias para identificar e pesquisar quadros",
            "De uma pesquisa rápida por imagem a um dossiê completo de procedência, estes guias cobrem o lado da "
            "pesquisa: como encontrar um quadro, como documentá-lo direito e como trabalhar com avaliadores e "
            "restauradores."),
    ),
    t1=dict(
        title="Original ou cópia? Teste grátis de 8 perguntas",
        desc=("Seu quadro é pintado à mão ou uma reprodução? Responda 8 perguntas sobre textura, pontos, laterais, "
              "numeração e verso e veja para onde as evidências apontam."),
        h1="Original ou cópia? Um teste de 8 perguntas",
        intro=("Observe o quadro com boa luz, com uma lupa ou o zoom do celular se tiver, e responda cada pergunta "
               "com sinceridade. Escolha “Não tenho certeza” quando não der para saber; isso não conta para nenhum lado."),
        yes="Sim",
        no="Não",
        unsure="Não tenho certeza",
        btn="Verificar",
        result="Resultado",
        qs=[
            ("texture", "Quando você ilumina a superfície de lado, dá para ver pinceladas em relevo, cristas ou "
             "grumos de tinta?", 2),
            ("dots", "Com lupa, você vê um padrão regular de pontinhos coloridos (como numa foto de revista) em vez "
             "de traços contínuos?", -2),
            ("edges", "A tinta continua pelas laterais da tela, com pinceladas irregulares onde ela dobra sobre o "
             "chassi?", 1),
            ("uniform", "A superfície inteira é perfeitamente plana, com exatamente o mesmo brilho em toda parte, "
             "até onde a imagem mostra pinceladas grossas?", -1),
            ("signature", "A assinatura é feita com tinta que fica por cima da superfície, e não impressa chapada "
             "dentro da imagem?", 1),
            ("edition", "Há um número como 25/200, a palavra “giclée”, “impressão” ou o carimbo de uma editora na "
             "frente, na margem ou no verso?", -2),
            ("back", "O verso mostra tela ou madeira envelhecida, etiquetas antigas, inscrições à mão ou marcas de "
             "chassi ou moldura?", 1),
            ("paper", "A imagem está em papel ou cartão fino com uma borda branca limpa, sem tinta, impressa ao "
             "redor?", -1),
        ],
        levels=[
            (-11, "Provavelmente uma impressão ou reprodução",
             "Várias pistas apontam para uma imagem impressa: padrões de pontos, números de tiragem, superfície "
             "plana e uniforme ou borda impressa. Mesmo assim, ela pode ter retoques à mão, e uma gravura original "
             "(água-forte, litografia, serigrafia) pode ter valor próprio. Um checklist não é autenticação; se a "
             "obra é importante para você, mostre a um avaliador qualificado."),
            (-1, "Inconclusivo: olhe com mais atenção",
             "As evidências são mistas ou você ficou em dúvida em vários pontos. Examine a superfície com lupa e "
             "com luz rasante, olhe o verso e leia nosso guia para diferenciar um original de uma impressão. Um "
             "checklist não é autenticação; um avaliador ou restaurador pode examinar a obra como se deve."),
            (3, "Sinais de uma pintura original",
             "As respostas apontam para tinta aplicada à mão: textura real, laterais pintadas, assinatura pintada e "
             "verso envelhecido. Isso sugere um quadro feito à mão, mas não quem o fez, quando nem quanto vale. Um "
             "checklist não é autenticação; para atribuição e valor, consulte um avaliador qualificado."),
        ],
        body="""<h2>Como o teste funciona</h2>
<p>Cada resposta soma ou subtrai pontos. Sinais de tinta aplicada à mão, como pinceladas em relevo, tinta envolvendo as laterais da tela, uma assinatura por cima da superfície e um verso envelhecido, aumentam a pontuação. Sinais de um processo de impressão, como um padrão regular de pontos, um número de tiragem, uma superfície perfeitamente uniforme ou uma borda branca impressa, diminuem. Responder “Não tenho certeza” não pontua, então o resultado reflete só o que você realmente conseguiu ver.</p>
<h2>Como observar a superfície</h2>
<p>Tire o quadro da parede se puder fazer isso com segurança e coloque-o perto de uma janela ou sob uma única luminária. Segure uma lanterna ou a luz do celular quase encostada na superfície. Essa <b>luz rasante</b> projeta sombras atrás de cada crista de tinta. Um óleo ou acrílica pintado à mão costuma mostrar textura irregular que acompanha as formas do quadro. Uma impressão é plana, ou mostra textura que não combina com a imagem, como a trama da tela impressa na imagem ou um gel transparente passado em redemoinhos aleatórios.</p>
<p>Depois use uma lupa, uma lupa de joalheiro ou o modo macro do celular. Litografias offset e impressões tipo revista são feitas de pontinhos organizados em rosetas. Impressões a jato de tinta e giclées mostram uma névoa fina e aleatória de pontos, mais visível nas áreas claras e nos céus. A tinta, ao contrário, mostra traços contínuos, cores misturadas dentro de um mesmo traço e, às vezes, pelos de pincel ou poeira presos na camada.</p>
<h2>Por que o verso importa</h2>
<p>O verso de um quadro costuma ser mais difícil de falsificar que a frente. Tela velha escurece e fica quebradiça, chassis de madeira encolhem e acumulam marcas, e etiquetas de moldureiros, marchands e exposições se acumulam com os anos. Uma tela branca brilhante, tecida à máquina, num chassi novinho grampeado atrás não descarta um original, mas torna improvável que seja um quadro antigo. Nosso guia sobre o verso do quadro explica o que significam as etiquetas e carimbos mais comuns.</p>
<h2>Casos difíceis</h2>
<ul>
<li><b>Impressões retocadas à mão:</b> uma tela impressa com pinceladas acrescentadas por cima. Procure textura que ignora a imagem embaixo e pontos visíveis nas áreas lisas.</li>
<li><b>Oleografias:</b> litografias coloridas do século XIX envernizadas e gofradas para imitar pinturas a óleo. A textura de tela é prensada no papel, e com lupa aparecem pontos.</li>
<li><b>Gravuras originais:</b> águas-fortes, xilogravuras, litografias e serigrafias feitas pelo artista ou com ele são originais por direito próprio, mesmo numeradas.</li>
<li><b>Cópias:</b> uma cópia pintada à mão de um quadro famoso passa no teste de textura, mas continua não sendo o original.</li>
</ul>
<p>Use o resultado como guia de onde olhar em seguida, não como veredito. Se o quadro puder ser importante, um avaliador qualificado ou um restaurador de pinturas pode confirmar o que ele é.</p>""",
        faq=[
            ("Uma impressão pode ter textura de pincelada?",
             "Sim. Muitas reproduções em tela recebem gel transparente ou acrílica para imitar o empaste, e algumas "
             "são retocadas à mão com tinta de verdade. Veja se a textura acompanha a imagem e procure pontos nas "
             "áreas lisas."),
            ("Uma gravura numerada não vale nada?",
             "Não necessariamente. Uma gravura original feita pelo artista, ou uma tiragem limitada assinada por um "
             "artista procurado, pode ter valor. Reproduções decorativas produzidas em massa costumam ter pouco "
             "valor de revenda."),
            ("Uma pontuação alta prova que meu quadro é autêntico?",
             "Não. Ela sugere que a tinta foi aplicada à mão, mas não quem pintou nem quando. Atribuição e "
             "autenticidade exigem o exame de um especialista."),
        ],
    ),
    t2=dict(
        title="Identificador de técnica: é óleo, acrílica, aquarela ou guache?",
        desc=("Não sabe com que seu quadro foi pintado? Responda 5 perguntas sobre suporte, brilho, textura, cor e "
              "rachaduras e descubra a técnica de pintura mais provável."),
        h1="Identificador de técnica: com que este quadro foi pintado?",
        intro=("Observe o quadro à luz do dia e de um ângulo baixo e escolha a resposta que melhor se encaixa. Cada "
               "resposta aponta para uma técnica, e a que somar mais pontos é a mais provável."),
        btn="Descobrir a técnica",
        result="Mais provável",
        read="Ler o guia",
        retake="Recomeçar",
        qs=[
            ("surface", "Sobre o que ele foi pintado?", [
                ("Tela esticada sobre um chassi de madeira", "oil-painting"),
                ("Um painel de madeira rígido com base branca lisa, às vezes com folha de ouro", "tempera"),
                ("Papel, muitas vezes com leve textura, talvez ondulado", "watercolor"),
                ("Uma parede rebocada ou um pedaço de reboco retirado de uma parede", "fresco"),
            ]),
            ("sheen", "Como a superfície reflete a luz?", [
                ("Brilho intenso e profundo ou acetinado, como madeira envernizada", "oil-painting"),
                ("Um acetinado uniforme, levemente plástico", "acrylic-painting"),
                ("Totalmente fosco e aveludado, como um cartaz", "gouache"),
                ("Empoeirado, sem nenhum brilho", "pastel"),
            ]),
            ("texture", "Como a tinta parece vista de perto?", [
                ("Traços grossos e amanteigados, com cristas macias que guardam as marcas do pincel", "oil-painting"),
                ("Traços grossos de bordas nítidas e emborrachadas, como se tivessem secado muito rápido", "acrylic-painting"),
                ("Fina e transparente: o papel aparece através da cor", "watercolor"),
                ("Linhas e aguadas pretas ou cinza, de pinceladas nítidas a uma névoa suave", "ink-painting"),
            ]),
            ("color", "Como as cores se comportam?", [
                ("Profundidade luminosa, como se a luz atravessasse várias camadas", "oil-painting"),
                ("Áreas chapadas e opacas, com cores claras pintadas de forma limpa sobre escuras", "gouache"),
                ("Aguadas suaves, manchas e bordas onde a cor molhada se espalhou", "watercolor"),
                ("Traços de cor pura que parecem giz e poderiam borrar", "pastel"),
            ]),
            ("age", "Há rachaduras ou sinais de idade?", [
                ("Uma rede fina de rachaduras em toda a superfície", "oil-painting"),
                ("Minúsculos traços hachurados e rachaduras finas num painel de madeira antigo", "tempera"),
                ("Nenhuma rachadura, cores vivas e frescas, parece bem moderno", "acrylic-painting"),
                ("Partes de reboco perdidas, manchas ou emendas onde seções da parede se juntam", "fresco"),
            ]),
        ],
        body="""<h2>Como o identificador de técnica funciona</h2>
<p>Toda técnica de pintura é simplesmente pigmento unido por um aglutinante, e o aglutinante define como a tinta parece e envelhece. O óleo secativo dá profundidade e brilho; o polímero acrílico seca rápido numa película plástica flexível; a goma arábica mantém a aquarela transparente e o guache fosco; a gema de ovo faz a têmpera secar depressa em traços finos; o reboco de cal prende os pigmentos do afresco na parede; o pastel quase não tem aglutinante; e a pintura a nanquim depende de fuligem ou pigmento em água e cola. Suas respostas apontam para a técnica cujo comportamento típico melhor combina com o que você vê.</p>
<h2>Dicas para responder melhor</h2>
<ul>
<li><b>Use luz rasante.</b> Luz baixa vinda de lado mostra empastes, marcas de pincel e rachaduras que não se veem de frente.</li>
<li><b>Olhe as bordas.</b> As laterais de uma tela ou as margens de uma folha muitas vezes mostram a tinta com mais sinceridade que o centro, sem verniz nem moldura.</li>
<li><b>Ignore o vidro.</b> Obras sobre papel costumam ser emolduradas com vidro, o que as faz parecer mais brilhantes do que são. Julgue o brilho só na superfície sem vidro.</li>
<li><b>Não teste com água nem solventes.</b> Esfregar um canto com pano úmido pode dissolver guache, borrar pastel ou levantar um verniz. Deixe testes com solvente para um restaurador.</li>
</ul>
<h2>Confusões comuns</h2>
<p>Óleo e acrílica são a dupla mais confundida, principalmente em obras modernas. A tinta acrílica é vendida para artistas desde os anos 1950, então um quadro datado com segurança antes disso não será acrílico. Aquarela e guache são ambos à base de água e muitas vezes usados juntos na mesma folha; a transparência é a diferença principal. Painéis antigos em têmpera envernizados podem parecer óleo, e muitos quadros dos séculos XV e XVI combinam os dois. Técnica mista é comum, então considere o resultado como a técnica principal mais provável, e não a única.</p>
<p>Se você tem uma foto da obra, o Painting Identifier também pode sugerir a técnica junto com o artista, a data e o período, e você pode fazer uma pergunta de acompanhamento sobre como ela foi pintada. De qualquer forma, use o resultado como ponto de partida: um restaurador de pinturas pode confirmar a técnica com lupa, luz ultravioleta e, se necessário, análises científicas.</p>""",
        faq=[
            ("Um quadro pode usar mais de uma técnica?",
             "Sim. Aquarela com toques de guache, base em têmpera com velaturas a óleo e pastel sobre guache são "
             "combinações comuns. O teste indica a técnica que melhor combina com o aspecto geral."),
            ("Como diferenciar óleo de acrílica sem danificar o quadro?",
             "Observe brilho, textura e laterais, confira a data e o verso da tela e compare com nosso guia óleo ou "
             "acrílica. Evite testes com solvente; um restaurador pode fazê-los com segurança se necessário."),
            ("Por que a técnica importa?",
             "Ela ajuda a datar a obra, orienta como limpar, emoldurar e guardar, e é uma das primeiras coisas que um "
             "avaliador ou restaurador vai querer saber."),
        ],
    ),
    disclaimer=("A identificação neste site e no app é educativa. Para o valor, a autenticidade ou a restauração "
                "de um quadro, consulte um avaliador ou restaurador qualificado."),
    not_found=("Página não encontrada",
               "A página que você procurava não existe ou mudou de endereço. Experimente as técnicas de pintura, o "
               "teste original ou cópia ou nossos guias."),
)
