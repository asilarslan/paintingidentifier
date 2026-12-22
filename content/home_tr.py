# Türkçe ana sayfa, arayüz metinleri ve iki araç (orijinal mi baskı mı kontrol listesi, teknik bulucu).
# Yalnızca mağaza sayfası ve gerçek uygulama ekranlarındaki bilgiler. Puan, fiyat, kullanıcı sayısı ya da doğruluk iddiası yok.

HOME = dict(
    name="Türkçe",
    locale="tr_TR",
    badge="tr-tr",
    hubs=dict(k1="/tr/resim-teknikleri/", k2="/tr/orijinal-mi/", k3="/tr/rehber/",
              t1="/tr/orijinal-mi-baski-mi/", t2="/tr/teknik-bulucu/"),
    title="Painting Identifier: Fotoğraftan Tablo Tanıma Uygulaması",
    desc=("Tablonun fotoğrafını çekin; ressamını, yılını, tekniğini, dönemini ve bugün nerede olduğunu öğrenin. "
          "Orijinal mi baskı mı, imza ve yaş rehberleri ücretsiz."),
    nav=dict(k1="Resim teknikleri", k2="Orijinal mi?", k3="Rehberler", t1="Orijinal mi baskı mı?", get="Uygulamayı indir"),
    eyebrow="iPhone ve Android için yapay zekâ destekli tablo tanıma",
    h1="Her tabloyu bir fotoğrafla tanıyın",
    sub=("Kameranızı müzedeki, galerideki, kitaptaki ya da kendi duvarınızdaki bir tabloya doğrultun. Painting "
         "Identifier tabloyu kimin, ne zaman, hangi teknikle ve hangi dönemde yaptığını, bugün nerede olduğunu ve "
         "ardındaki hikâyeyi anlatır; sonra sohbette yeni sorular sormanıza izin verir."),
    compat="iPhone ve Android'de ücretsiz · iOS 17.5+ · Premium abonelik",
    qr="Uygulamayı indirmek için okutun",
    ex_h2="Uygulamadan gerçek yanıtlar",
    ex_lead=("Bunlar Painting Identifier'ın gerçek ekranları: tek bir fotoğraf yeterli; uygulama ressamı, tarihi, "
             "tekniği, yeri, dönemi, eserin bugün nerede olduğunu ve tarihçesini yanıtlıyor."),
    ex=[(1, "Çığlık"), (2, "Napolyon Alpleri Geçerken"), (4, "Babil Kulesi")],
    k1_h2="Resim teknikleri nasıl anlaşılır?",
    k1_lead=("Yağlı boya, akrilik, suluboya, guaj, tempera, fresk, pastel ve mürekkep, her biri gözle görülür izler "
             "bırakır. Yüzeyde, kenarlarda ve arka yüzde nelere bakacağınızı öğrenin."),
    k2_h2="Tablonuz orijinal mi?",
    k2_lead=("Orijinal mi baskı mı, kaç yaşında, imza kime ait ve arkadaki etiketler ne anlatıyor: bir uzmana "
             "başvurmadan önce evde yapabileceğiniz pratik kontroller."),
    k3_h2="Bir tabloyu tanıma ve araştırma rehberleri",
    tools_h2="Ücretsiz araçlar",
    t1_h2="Orijinal mi baskı mı? 8 soruluk kontrolü yapın",
    t1_p=("Doku, kenarlar, noktalar, numaralandırma ve eserin arka yüzü hakkında sekiz kısa soruyu yanıtlayın; "
          "ipuçlarının elle boyanmış bir orijinali mi yoksa bir reprodüksiyonu mu gösterdiğini görün."),
    t1_btn="Kontrole başla",
    t2_h2="Hangi teknik? Teknik bulucuyu deneyin",
    t2_p=("Yüzey, parlaklık, doku, renk ve çatlaklar hakkındaki beş soru; karşınızdakinin yağlı boya, akrilik, "
          "suluboya, guaj, tempera, fresk, pastel ya da mürekkep olup olmadığını tahmin eder."),
    t2_btn="Tekniği bul",
    how_h2="Nasıl çalışır?",
    steps=[
        ("Fotoğraf çekin ya da yükleyin", "Tabloyu tam karşıdan fotoğraflayın veya galerinizden bir görsel seçin. "
         "Müzedeki, galerideki, kitaptaki ve evdeki tablolarla çalışır."),
        ("Yanıtı okuyun", "Uygulama sohbet içinde ressamı, tarihi, tekniği, yeri, dönemi, tablonun bugün nerede "
         "olduğunu ve tarihçesini anlatır."),
        ("Yeni sorular sorun", "Üslubu, sembolleri ya da ressamın hayatını mı merak ediyorsunuz? Sorunuzu yazın ve "
         "sohbete devam edin."),
    ],
    features_h2="Neler sunar?",
    features=[
        ("Ressam ve tarih", "Tabloyu kimin, ne zaman yaptığı; ait olduğu dönem ve sanat akımıyla birlikte."),
        ("Teknik ve yer", "Tuval üzerine yağlı boya, ahşap pano üzerine tempera ya da fresk ve eserin yapıldığı yer."),
        ("Bugün nerede?", "Tablonun güncel durumu; örneğin onu barındıran müze ya da koleksiyon."),
        ("Ardındaki hikâye", "Tablonun tarihçesi, siparişi ve anlamı, sade bir dille anlatılır."),
        ("Sohbette ek sorular", "Üslubu, ayrıntıları, sembolleri ya da ressamın diğer eserlerini aynı sohbette sorun."),
        ("Kendi dilinizde", "Uygulama Türkçe, İngilizce, Almanca, İspanyolca, Fransızca, Portekizce, İtalyanca, "
         "Japonca ve daha fazla dilde kullanılabilir."),
    ],
    shots_alt=[
        "Painting Identifier, Edvard Munch'un Çığlık tablosunu anlatıyor: ressam, tarih, teknik, yer ve tarihçe",
        "Painting Identifier, Jacques-Louis David'in Napolyon Alpleri Geçerken tablosunu anlatıyor",
        "Painting Identifier, Yaşlı Pieter Bruegel'in Babil Kulesi tablosunu anlatıyor",
    ],
    faq_h2="Sık sorulan sorular",
    faq=[
        ("Bir tabloyu fotoğraftan nasıl tanırım?",
         "Painting Identifier'ı açın, tablonun fotoğrafını çekin ya da galerinizden yükleyin; uygulama ressamı, "
         "tarihi, tekniği, dönemi, eserin bugün nerede olduğunu ve tarihçesini yanıtlar. Tabloyu tam karşıdan, "
         "eşit ışıkta ve tamamı kadrajda olacak şekilde çekin."),
        ("Yalnızca ünlü tablolarla mı çalışır, evdeki tablolarla da olur mu?",
         "Evet, kendi duvarınızdaki ya da bir kitaptaki tablo dahil her resmi fotoğraflayabilirsiniz. Ünlü eserleri "
         "adlandırmak en kolayıdır; bilinmeyen ya da imzasız bir resim için uygulama olası üslubu, dönemi ve tekniği "
         "anlatır, bu da araştırmanız için bir başlangıç noktası olur."),
        ("Uygulama tablomun ne kadar ettiğini söyleyebilir mi?",
         "Hayır. Painting Identifier tabloları tanır ve açıklar; değer biçmez ve orijinallik onayı vermez. Değer "
         "tespiti için nitelikli, bağımsız bir eksper ya da güvenilir bir müzayede evine danışın."),
        ("Tablomun orijinal mi baskı mı olduğunu söyleyebilir mi?",
         "Uygulama sanat eserlerinin orijinalliğini onaylamaz. Ücretsiz orijinal mi baskı mı kontrol listemiz ve "
         "rehberlerimiz nokta desenleri, fırça dokusu ve baskı numaraları gibi neye bakmanız gerektiğini gösterir; "
         "ama bir orijinali ancak uzman incelemesi doğrulayabilir."),
        ("Tablo hakkında soru sorabilir miyim?",
         "Evet. İlk yanıttan sonra sohbete yeni sorular yazabilirsiniz; örneğin semboller, teknik ya da aynı "
         "ressamın diğer eserleri hakkında."),
        ("Uygulama hangi dilleri destekliyor?",
         "Uygulama arayüzü Türkçe, İngilizce, Almanca, İspanyolca, Fransızca, Portekizce, İtalyanca, Japonca ve "
         "daha fazla dilde kullanılabilir."),
        ("Painting Identifier ücretsiz mi?",
         "Uygulama iPhone ve Android'de ücretsiz indirilebilir. Bazı özellikler Premium abonelik gerektirir; güncel "
         "seçenekler için App Store veya Google Play sayfasına bakın."),
    ],
    cta_h2="Neye baktığınızı bilin",
    cta_p="Bir tablonun fotoğrafını çekin; ressamını, tarihini, tekniğini ve hikâyesini saniyeler içinde öğrenin, sonra dilediğinizi sorun.",
    footer_app="Uygulama",
    footer_k1="Teknikler",
    footer_more="Daha fazla",
    footer_legal="Yasal",
    privacy="Gizlilik Politikası",
    terms="Kullanım Koşulları",
    copyright="Painting Identifier",
    sticky="Tablo tanı",
    home="Ana sayfa",
    related="İlgili rehberler",
    updated="Güncellendi",
    inline_cta="Önünüzde bir tablo mu var? Painting Identifier ile fotoğrafını çekin ve aklınıza gelen soruları sorun.",
    back="Geri",
    example="Painting Identifier uygulamasından gerçek ekran",
    facts="Bir bakışta",
    credit="Fotoğraf",
    hub=dict(
        k1=("Resim Teknikleri: Tablonun Tekniği Nasıl Anlaşılır?",
            "Yağlı boya, akrilik, suluboya, guaj, tempera, fresk, pastel ve mürekkebi yüzey, parlaklık, doku, "
            "çatlak ve zemine bakarak ayırt edin; ünlü örneklerle.",
            "Resim teknikleri ve nasıl tanınırlar",
            "Her teknik parmak izi bırakır: ışığın yüzeyde nasıl durduğu, boyanın nasıl katmanlandığı, nasıl "
            "çatladığı ve neyin üzerine yapıldığı. Bu rehberler neye bakmanız gerektiğini, hangi tekniklerin kolayca "
            "karıştırıldığını ve hiçbir şeye zarar vermeden nasıl kontrol edeceğinizi gösterir."),
        k2=("Tablom Orijinal mi? Evde Yapabileceğiniz Kontroller",
            "Orijinal mi baskı mı, giclée mi elle boyanmış mı, kaç yaşında, imza kimin ve arka yüz ne anlatıyor: "
            "uzmana gitmeden önce yapabileceğiniz pratik kontroller.",
            "Orijinal mi? Elinizdeki tabloyu tanıyın",
            "Tavan arasında bir tablo mu buldunuz, mirasla mı kaldı ya da bit pazarından mı aldınız? Buradan "
            "başlayın. Bu rehberler ön yüzdeki, kenarlardaki ve arka yüzdeki fiziksel kanıtları adım adım ele alır, "
            "bunların neyi kanıtlayıp neyi kanıtlayamayacağını açıklar ve ne zaman bir uzmana başvurmanız gerektiğini söyler."),
        k3=("Rehberler: Bir Tabloyu Tanıma, Araştırma ve Belgeleme",
            "Görselle ya da tarifle tablo bulma, imzasız eserler, durum kontrolü, fotoğraflama, ekspertiz ve "
            "provenans araştırması için adım adım rehberler.",
            "Tablo tanıma ve araştırma rehberleri",
            "Hızlı bir tersine görsel aramadan eksiksiz bir provenans dosyasına kadar bu rehberler işin araştırma "
            "yanını anlatır: bir tabloyu nasıl bulacağınızı, doğru şekilde nasıl belgeleyeceğinizi ve eksperler ile "
            "restoratörlerle nasıl çalışacağınızı."),
    ),
    t1=dict(
        title="Orijinal mi Baskı mı? Ücretsiz 8 Soruluk Tablo Kontrolü",
        desc=("Tablonuz elle mi boyanmış, yoksa bir reprodüksiyon mu? Doku, noktalar, kenarlar, numaralandırma ve "
              "arka yüzle ilgili 8 soruyu yanıtlayın, sonucu görün."),
        h1="Orijinal mi baskı mı? 8 soruluk kontrol listesi",
        intro=("Tabloya iyi bir ışıkta, varsa bir büyüteçle ya da telefonunuzun yakınlaştırmasıyla bakın ve her soruyu "
               "dürüstçe yanıtlayın. Emin olamadığınızda \"Emin değilim\" seçeneğini işaretleyin; sonuca hiçbir yönde etki etmez."),
        yes="Evet",
        no="Hayır",
        unsure="Emin değilim",
        btn="Kontrol et",
        result="Sonuç",
        qs=[
            ("texture", "Yüzeyi yandan aydınlattığınızda kabarık fırça darbeleri, sırtlar ya da boya topakları "
             "görebiliyor musunuz?", 2),
            ("dots", "Büyüteçle baktığınızda kesintisiz fırça izleri yerine (dergi fotoğrafındaki gibi) düzenli, "
             "minicik renkli noktalardan oluşan bir desen görüyor musunuz?", -2),
            ("edges", "Boya tuvalin kenarlarından dolaşarak devam ediyor mu; tuvalin kasnağa sarıldığı yerde düzensiz "
             "fırça izleri var mı?", 1),
            ("uniform", "Resimde kalın fırça darbeleri görünen yerler dahil, bütün yüzey tamamen düz ve her yerde "
             "aynı parlaklıkta mı?", -1),
            ("signature", "İmza, görüntünün içine düz basılmış olmak yerine yüzeyin üstünde duran boyayla mı "
             "atılmış?", 1),
            ("edition", "Ön yüzde, kenar boşluğunda ya da arkada 25/200 gibi bir numara, 'giclée', 'baskı' "
             "yazısı veya bir yayıncı damgası var mı?", -2),
            ("back", "Arka yüzde eskimiş tuval ya da ahşap, eski etiketler, el yazısı notlar veya kasnak ya da "
             "çerçeve izleri görülüyor mu?", 1),
            ("paper", "Görüntü, çevresinde temiz, boyasız beyaz bir kenar basılmış bir kâğıt ya da ince karton "
             "üzerinde mi?", -1),
        ],
        levels=[
            (-11, "Büyük olasılıkla baskı ya da reprodüksiyon",
             "Birkaç ipucu basılı bir görüntüyü gösteriyor: nokta desenleri, baskı numaraları, düz ve tekdüze bir "
             "yüzey ya da basılı bir kenar. Yine de üzerine elle fırça darbeleri eklenmiş olabilir; ayrıca orijinal "
             "bir baskının (gravür, litografi, serigrafi) kendi başına bir değeri olabilir. Kontrol listesi orijinallik "
             "onayı değildir; eser sizin için önemliyse nitelikli bir ekspere gösterin."),
            (-1, "Belirsiz: daha yakından bakın",
             "Kanıtlar karışık ya da birkaç noktada emin olamadınız. Yüzeyi büyüteçle ve yandan gelen ışıkta "
             "inceleyin, arka yüzü kontrol edin ve orijinali baskıdan ayırma rehberimizi okuyun. Kontrol listesi "
             "orijinallik onayı değildir; bir eksper ya da restoratör eseri gerektiği gibi inceleyebilir."),
            (3, "Orijinal tablo belirtileri",
             "Yanıtlar elle uygulanmış boyayı gösteriyor: gerçek doku, boyanmış kenarlar, boyayla atılmış imza ve "
             "eskimiş bir arka yüz. Bu, el yapımı bir tabloya işaret eder; ama onu kimin, ne zaman yaptığını ya da "
             "değerini söylemez. Kontrol listesi orijinallik onayı değildir; atıf ve değer için nitelikli bir ekspere danışın."),
        ],
        body="""<h2>Kontrol listesi nasıl çalışır?</h2>
<p>Her yanıt puan ekler ya da düşer. Kabarık fırça darbeleri, tuval kenarlarından dolaşan boya, yüzeyin üstünde duran bir imza ve eskimiş bir arka yüz gibi elle uygulanmış boya belirtileri puanı yükseltir. Düzenli bir nokta deseni, baskı numarası, kusursuz tekdüze bir yüzey ya da basılı beyaz bir kenar gibi baskı sürecine ait belirtiler puanı düşürür. "Emin değilim" yanıtı puan getirmez; böylece sonuç yalnızca gerçekten görebildiklerinizi yansıtır.</p>
<h2>Yüzeye nasıl bakmalı?</h2>
<p>Güvenle yapabiliyorsanız tabloyu duvardan indirin ve bir pencerenin yanına ya da tek bir lambanın altına koyun. Bir el fenerini ya da telefonunuzun ışığını yüzeye neredeyse yatay tutun. Bu <b>yan ışık</b> her boya sırtının arkasına gölge düşürür. Elle boyanmış bir yağlı boya ya da akrilik genellikle resimdeki biçimleri izleyen düzensiz bir doku gösterir. Baskı ise düzdür ya da görüntüyle uyuşmayan bir doku taşır: resmin içine basılmış tuval örgüsü ya da üzerine rastgele kıvrımlarla sürülmüş şeffaf jel gibi.</p>
<p>Ardından bir büyüteç, kuyumcu lupu ya da telefonunuzun makro modunu kullanın. Ofset litografiler ve dergi tarzı baskılar rozetler hâlinde dizilmiş minicik noktalardan oluşur. Mürekkep püskürtmeli ve giclée baskılar en çok açık renkli alanlarda ve gökyüzünde görülen ince, rastgele bir nokta serpintisi gösterir. Boya ise tersine kesintisiz fırça darbeleri, tek bir darbe içinde karışmış renkler ve zaman zaman katmana sıkışmış fırça kılları ya da toz gösterir.</p>
<h2>Arka yüz neden önemli?</h2>
<p>Bir tablonun arka yüzünü taklit etmek çoğu zaman ön yüzünden daha zordur. Eski tuval koyulaşır ve kırılganlaşır, ahşap kasnaklar küçülür ve iz toplar; çerçeveciler, galeriler ve sergilerden kalan etiketler yıllar içinde birikir. Arkasından zımbalanmış yepyeni bir kasnak üzerindeki bembeyaz, makine dokuması bir tuval orijinal olasılığını dışlamaz; ama eski bir tablo olma ihtimalini zayıflatır. Tablonun arka yüzü rehberimiz yaygın etiket ve damgaların ne anlama geldiğini açıklar.</p>
<h2>Yanıltıcı durumlar</h2>
<ul>
<li><b>Elle rötuşlanmış baskılar:</b> üzerine fırça darbeleri eklenmiş basılı bir tuval. Alttaki görüntüyü umursamayan dokuya ve düz alanlarda görünen noktalara bakın.</li>
<li><b>Oleograflar:</b> yağlı boya tabloları taklit etmek için verniklenip kabartılmış 19. yüzyıl renkli litografileri. Tuval dokusu kâğıda bastırılmıştır ve büyüteç altında noktalar görünür.</li>
<li><b>Orijinal baskılar:</b> sanatçının kendisi ya da onunla birlikte yapılan gravür, ağaç baskı, litografi ve serigrafiler numaralı olsalar da kendi başlarına orijinal eserdir.</li>
<li><b>Kopyalar:</b> ünlü bir tablonun elle boyanmış kopyası doku testini geçer ama yine de orijinal değildir.</li>
</ul>
<p>Kontrol sırasında tabloyu tutarken temiz ve kuru ellerle, kenarlarından kavrayın; boyalı yüzeye dokunmayın, bant yapıştırmayın ve etiketleri sökmeyin. Arka yüzün ve imzanın net fotoğraflarını çekip saklamak, ileride bir uzmanla konuşurken de işinizi kolaylaştırır.</p>
<p>Sonucu bir hüküm olarak değil, bundan sonra nereye bakacağınızı gösteren bir yol haritası olarak kullanın. Tablo önemli olabilirse nitelikli bir eksper ya da tablo restoratörü onun ne olduğunu doğrulayabilir.</p>""",
        faq=[
            ("Bir baskıda fırça dokusu olabilir mi?",
             "Evet. Birçok tuval reprodüksiyonuna kalın boyayı taklit etmek için şeffaf jel ya da akrilik sürülür, "
             "bazılarına da elle gerçek boya eklenir. Dokunun görüntüyü izleyip izlemediğine bakın ve düz alanlarda "
             "nokta arayın."),
            ("Numaralı bir baskı değersiz midir?",
             "Her zaman değil. Sanatçının yaptığı orijinal bir baskı ya da aranan bir sanatçının imzaladığı sınırlı "
             "bir edisyon değerli olabilir. Seri üretim dekoratif reprodüksiyonların yeniden satış değeri genellikle düşüktür."),
            ("Yüksek puan tablomun gerçek olduğunu kanıtlar mı?",
             "Hayır. Boyanın elle uygulandığını düşündürür, ama kimin ya da ne zaman boyadığını söylemez. Atıf ve "
             "orijinallik için uzman incelemesi gerekir."),
        ],
    ),
    t2=dict(
        title="Teknik Bulucu: Yağlı Boya mı, Akrilik mi, Suluboya mı?",
        desc=("Tablonuzun hangi boyayla yapıldığından emin değil misiniz? Yüzey, parlaklık, doku, renk ve "
              "çatlaklarla ilgili 5 soruyu yanıtlayın, tekniği bulun."),
        h1="Teknik bulucu: bu tablo neyle yapılmış?",
        intro=("Tabloya gün ışığında ve alçak bir açıdan bakın, sonra en uygun yanıtı seçin. Her yanıt bir tekniği "
               "işaret eder; en çok puan alan teknik en olası eşleşmenizdir."),
        btn="Tekniği bul",
        result="En olası",
        read="Rehberi oku",
        retake="Baştan başla",
        qs=[
            ("surface", "Neyin üzerine yapılmış?", [
                ("Ahşap bir kasnağa gerilmiş tuval", "oil-painting"),
                ("Düzgün beyaz astarlı sert bir ahşap pano, bazen altın varaklı", "tempera"),
                ("Kâğıt; genellikle hafif dokulu, belki dalgalanmış", "watercolor"),
                ("Sıva bir duvar ya da duvardan sökülmüş bir sıva parçası", "fresco"),
            ]),
            ("sheen", "Yüzey ışığı nasıl yansıtıyor?", [
                ("Verniklenmiş ahşap gibi derin, dolgun bir parlaklık ya da saten", "oil-painting"),
                ("Düzgün, hafif plastik görünümlü saten bir parlaklık", "acrylic-painting"),
                ("Afiş gibi tamamen mat ve kadifemsi", "gouache"),
                ("Tozlu ve pudramsı, hiç parlaklık yok", "pastel"),
            ]),
            ("texture", "Boyanın kendisi yakından nasıl görünüyor?", [
                ("Fırça izlerini koruyan, yumuşak tepeli kalın, tereyağı kıvamında darbeler", "oil-painting"),
                ("Çok hızlı donmuş gibi keskin, lastiğimsi kenarlı kalın darbeler", "acrylic-painting"),
                ("İnce ve saydam: kâğıt rengin altından görünüyor", "watercolor"),
                ("Keskin fırça çizgilerinden yumuşak bir puslu tona uzanan siyah ya da gri çizgiler ve lavilar", "ink-painting"),
            ]),
            ("color", "Renkler nasıl davranıyor?", [
                ("Işık birkaç katmandan geçiyormuş gibi parlayan bir derinlik", "oil-painting"),
                ("Düz, örtücü alanlar; açık renkler koyuların üzerine temizce boyanmış", "gouache"),
                ("Islak rengin yayıldığı yumuşak lavilar, çiçeklenmeler ve kenarlar", "watercolor"),
                ("Tebeşir gibi görünen ve dağılabilecek saf renk darbeleri", "pastel"),
            ]),
            ("age", "Çatlak ya da yaşlanma belirtisi var mı?", [
                ("Bütün yüzeye yayılmış ince bir çatlak ağı", "oil-painting"),
                ("Eski bir ahşap pano üzerinde minicik tarama darbeleri ve ince çatlaklar", "tempera"),
                ("Hiç çatlak yok, canlı ve taze renkler, oldukça modern görünüyor", "acrylic-painting"),
                ("Dökülmüş sıva parçaları, lekeler ya da duvar bölümlerinin birleştiği ek yerleri", "fresco"),
            ]),
        ],
        body="""<h2>Teknik bulucu nasıl çalışır?</h2>
<p>Her resim tekniği aslında bir bağlayıcıyla bir arada tutulan pigmenttir ve boyanın nasıl görüneceğini, nasıl yaşlanacağını bağlayıcı belirler. Kuruyan yağ derinlik ve parlaklık verir; akrilik polimer hızla kuruyup esnek bir plastik film oluşturur; arap zamkı suluboyayı saydam, guajı mat tutar; yumurta sarısı temperanın ince darbelerle hızla kurumasını sağlar; kireç sıva fresk pigmentlerini duvara hapseder; pastelde neredeyse hiç bağlayıcı yoktur; mürekkep resmi ise suyla ve tutkalla karıştırılmış is ya da pigmente dayanır. Yanıtlarınız, tipik davranışı gördüklerinize en iyi uyan tekniği işaret eder.</p>
<h2>Daha doğru yanıtlar için ipuçları</h2>
<ul>
<li><b>Yan ışık kullanın.</b> Alçak bir yan açıdan gelen ışık, karşıdan bakınca göremediğiniz kalın boyayı, fırça izlerini ve çatlakları ortaya çıkarır.</li>
<li><b>Kenarlara bakın.</b> Tuvalin yanları ya da kâğıdın kenar boşlukları, vernik ya da çerçeve olmadan, boyayı çoğu zaman ortadan daha dürüst gösterir.</li>
<li><b>Camı hesaba katmayın.</b> Kâğıt üzerindeki eserler genellikle cam arkasında çerçevelenir ve bu onları olduğundan daha parlak gösterir. Parlaklığı yalnızca camsız yüzeyde değerlendirin.</li>
<li><b>Su ya da çözücüyle test etmeyin.</b> Bir köşeyi nemli bezle ovmak guajı çözebilir, pasteli dağıtabilir ya da verniği kaldırabilir. Çözücü testlerini bir restoratöre bırakın.</li>
</ul>
<h2>Sık yapılan karışıklıklar</h2>
<p>En sık karıştırılan ikili, özellikle modern eserlerde, yağlı boya ve akriliktir. Akrilik boya sanatçılara 1950'lerden beri satılmaktadır; bu yüzden kesin olarak daha önceye tarihlenen bir tablo akrilik olamaz. Suluboya ve guaj ikisi de su bazlıdır ve çoğu zaman aynı kâğıtta birlikte kullanılır; temel fark saydamlıktır. Eski, verniklenmiş tempera panolar yağlı boya gibi görünebilir ve 15. ile 16. yüzyıldan birçok tablo ikisini birlikte kullanır. Karışık teknik yaygındır; bu nedenle sonucu tek teknik olarak değil, en olası ana teknik olarak değerlendirin.</p>
<h2>Tarih ipuçlarıyla birlikte düşünün</h2>
<p>Teknik tek başına her şeyi söylemez, ama tarihle birleştiğinde güçlü bir ipucu olur. 19. yüzyıla ait görünen ama akrilik özellikleri taşıyan bir tablo, ya sonradan yapılmış bir kopyadır ya da üzerinde geç dönem rötuşlar vardır. Tersine, ince çatlaklarla kaplı, sararmış verniği olan ve ahşap pano üzerine yapılmış bir resim büyük olasılıkla çok daha eskidir. Arka yüzdeki etiketler, kasnak ve çivi türleri de tahmininizi destekleyebilir.</p>
<p>Eserin bir fotoğrafı varsa Painting Identifier da ressam, tarih ve dönemle birlikte tekniği önerebilir; nasıl boyandığını da sohbette sorabilirsiniz. Her iki durumda da sonucu bir başlangıç noktası olarak kullanın: bir tablo restoratörü tekniği büyütme, UV ışığı ve gerekirse bilimsel analizle doğrulayabilir.</p>""",
        faq=[
            ("Bir tabloda birden fazla teknik kullanılabilir mi?",
             "Evet. Guaj vurgulu suluboya, yağlı boya sırlı tempera alt boyama ve guaj üzerine pastel oldukça yaygındır. "
             "Test, genel görünüme en iyi uyan tekniği söyler."),
            ("Tabloya zarar vermeden yağlı boyayı akrilikten nasıl ayırırım?",
             "Parlaklığa, dokuya ve kenarlara bakın, tarihi ve tuvalin arkasını kontrol edin ve yağlı boya mı akrilik mi "
             "rehberimizle karşılaştırın. Çözücü testlerinden kaçının; gerekirse bir restoratör bunları güvenle yapabilir."),
            ("Teknik neden önemli?",
             "Eseri tarihlendirmeye yardım eder; nasıl temizlenmesi, çerçevelenmesi ve saklanması gerektiğini belirler "
             "ve bir eksperin ya da restoratörün ilk bilmek isteyeceği şeylerden biridir."),
        ],
    ),
    disclaimer=("Bu sitedeki ve uygulamadaki tanımlamalar bilgilendirme amaçlıdır. Bir tablonun değeri, orijinalliği "
                "ya da restorasyonu için nitelikli bir eksper veya restoratöre danışın."),
    not_found=("Sayfa bulunamadı",
               "Aradığınız sayfa yok ya da taşınmış. Resim tekniklerine, orijinal mi baskı mı kontrolüne ya da "
               "rehberlerimize göz atın."),
)
