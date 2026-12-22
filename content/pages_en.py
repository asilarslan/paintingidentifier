# English content pages: painting techniques (k1), is it original? (k2) and guides (k3).
# Accurate art and conservation facts; app claims limited to the store listing and real screenshots.
# The app identifies and explains paintings. It never values or authenticates them.

PAGES = [
dict(
    key="oil-painting", kind="k1", lang="en", path="/painting-techniques/oil-painting/",
    title="Oil Painting: How to Recognize an Oil Painting",
    desc=("How to tell if a painting is oil: gloss, depth, impasto, cracks, canvas and the back. Look-alikes, "
          "famous examples and the mistakes people make when checking."),
    h1="Oil painting: how to recognize it",
    intro=("Oil paint is pigment bound in a drying oil, most often linseed, and it has dominated Western easel "
           "painting for more than five centuries. Its slow drying, deep color and distinctive way of ageing "
           "leave clues you can learn to read."),
    facts=[("Binder", "Linseed or other drying oil (walnut, poppy, safflower)"),
           ("Surface", "Canvas, wooden panel, copper, board"),
           ("Look", "Rich depth, satin to high gloss, blended or thick strokes"),
           ("Drying", "Touch-dry in days to weeks; cures over months and years"),
           ("Used since", "Widespread in Europe from the 15th century")],
    body="""<h2>What makes oil paint different</h2>
<p>Oil paint does not dry by evaporation. The oil reacts with oxygen and slowly hardens into a tough, slightly flexible film. That slow drying gave painters time to blend colors smoothly on the canvas, to build up thin transparent <b>glazes</b> one over another, and to pile paint into thick <b>impasto</b> that keeps the exact shape of the brush. These three habits, smooth blending, luminous glazing and sculptural texture, are the main visual signs of oil.</p>
<h2>How to recognize an oil painting</h2>
<ol class="checks">
<li><b>Depth and glow.</b> Dark passages look deep rather than flat, because light passes through layers of oil-rich paint and varnish. Shadows in old portraits often look almost like stained glass.</li>
<li><b>Brush marks that hold their shape.</b> In raking light, thick strokes show soft, rounded ridges and the tracks of individual bristles.</li>
<li><b>Sheen.</b> Most oil paintings were varnished and have a satin to glossy surface. Gloss may vary from area to area where the paint is thicker or richer in oil.</li>
<li><b>Ageing.</b> Older oils usually show <b>craquelure</b>, a fine network of cracks across the paint, and the varnish may have yellowed, giving the whole picture a warm, golden cast.</li>
<li><b>The support.</b> Canvas on a wooden stretcher is most common from the 17th century onwards; earlier and smaller works are often on oak or poplar panels, and some on copper.</li>
<li><b>The back.</b> On unprimed canvas or paper, oil can leave a brownish halo where the oil has soaked into the fibres.</li>
</ol>
<h2>Look-alikes</h2>
<ul>
<li><b>Acrylic.</b> Dries in minutes, so blending is harder and edges look crisper. The sheen is usually more even and slightly plastic. See our oil vs acrylic guide.</li>
<li><b>Tempera.</b> Old egg-tempera panels can look like oil once varnished, but tempera is built from tiny hatched strokes rather than blended passages. Many 15th-century panels combine both.</li>
<li><b>Oleographs and canvas prints.</b> Reproductions embossed or brushed with gel to mimic brushwork. Under magnification they reveal printed dots.</li>
<li><b>Water-mixable oils and alkyds.</b> Modern variants of oil paint that look very similar; usually only a conservator can tell them apart.</li>
</ul>
<h2>Famous examples</h2>
<p>Jan van Eyck's <b>Arnolfini Portrait</b> (1434) shows the jewel-like glazing of early Netherlandish oil painting on oak panel. Titian's late works and Rembrandt's portraits show heavy impasto; Rembrandt's <b>Night Watch</b> (1642) is a famous large oil on canvas. Vincent van Gogh's <b>The Starry Night</b> (1889) shows thick, directional strokes, and Claude Monet's series paintings show fast, broken touches of color applied wet into wet. Edvard Munch's <b>The Scream</b> exists in several versions; the famous 1893 version is not oil at all but tempera and crayon on cardboard, a useful reminder that a "painting" is not always an oil.</p>
<h2>Common mistakes</h2>
<ul>
<li><b>Assuming every framed picture on canvas is oil.</b> Canvas prints and acrylics are far more common in homes than old oils.</li>
<li><b>Cleaning with water, soap or household products.</b> These can strip varnish, lift flaking paint or leave a haze. Dust gently and leave cleaning to a conservator.</li>
<li><b>Treating yellow varnish as damage to the paint.</b> Old varnish can usually be removed safely by a professional, revealing the original colors.</li>
</ul>
<p>If you photograph an oil painting with Painting Identifier, the app tells you the artist, date, medium, period and where the work is now when it recognizes it, and you can ask follow-up questions about technique. Identifying the medium is only the start: for authenticity, condition or value, consult a qualified appraiser or paintings conservator.</p>""",
    faq=[("How can I tell if a painting is oil or acrylic?",
          "Oil usually has more depth, softer blended transitions and a varied gloss, and older oils show fine "
          "cracks and yellowed varnish. Acrylic has crisper edges, an even satin sheen and rarely cracks. "
          "Acrylic paint was not sold to artists before the 1950s."),
         ("How long does an oil painting take to dry?",
          "Thin layers are touch-dry in a few days to two weeks, thick impasto can take months, and the film "
          "keeps curing for years. Traditionally painters waited six months or more before varnishing."),
         ("Why has my oil painting turned yellow?",
          "Most often the natural resin varnish has yellowed with age and dirt. The oil itself can also yellow "
          "slightly, especially when kept in the dark. A conservator can assess whether cleaning is safe."),
         ("Can I clean an oil painting myself?",
          "Only light dusting with a soft, dry brush is safe. Never use water, bread, potatoes or cleaning "
          "products; ask a paintings conservator for anything more.")],
    related=["oil-vs-acrylic", "craquelure-cracks", "painting-care-and-cleaning"],
),
dict(
    key="acrylic-painting", kind="k1", lang="en", path="/painting-techniques/acrylic-painting/",
    title="Acrylic Painting: How to Identify Acrylic Paint",
    desc=("How to recognize an acrylic painting: fast-drying polymer paint with crisp edges, even sheen and "
          "bright color. Dating clues, look-alikes and common mistakes."),
    h1="Acrylic painting: how to identify it",
    intro=("Acrylic paint is pigment suspended in an acrylic polymer emulsion that dries quickly by evaporation "
           "into a flexible, water-resistant film. It is a 20th-century invention, which makes it one of the "
           "most useful dating clues on any painting."),
    facts=[("Binder", "Acrylic polymer emulsion"),
           ("Surface", "Canvas, primed board, paper, almost anything"),
           ("Look", "Bright color, even satin or matte sheen, crisp edges"),
           ("Drying", "Minutes to an hour; water-resistant once dry"),
           ("Used since", "Artists' acrylics sold from the 1950s")],
    body="""<h2>What acrylic paint is</h2>
<p>Solvent-based acrylic resin paints were made for artists in the late 1940s, and water-based acrylic emulsion paints for artists reached the market in the mid-1950s. They spread rapidly in the 1960s through Pop Art, Color Field painting and hobby painting alike. Acrylic dries as the water evaporates, leaving a tough plastic film that stays flexible, resists water once dry and does not yellow the way oil and varnish can.</p>
<h2>The single most useful clue: the date</h2>
<p>Because artists' acrylics did not exist before the mid-20th century, any painting that is genuinely 19th-century or older cannot be acrylic. If a "Victorian" landscape turns out to be acrylic, it is a later copy or a modern work in an old style. The reverse also helps: an acrylic painting is almost certainly from the 1950s or later. There are therefore no acrylic works by the Old Masters or the Impressionists.</p>
<h2>How to recognize an acrylic painting</h2>
<ol class="checks">
<li><b>Even sheen.</b> Acrylic usually dries to a uniform satin or matte finish, sometimes slightly plastic-looking, without the deep glow of oil glazes.</li>
<li><b>Crisp edges and flat areas.</b> Because it dries fast, blending is limited. Expect hard edges, flat fields of color, taped lines and layered opaque strokes.</li>
<li><b>Texture that looks set.</b> Thick strokes have sharp, slightly rubbery peaks rather than the soft, buttery ridges of oil. Heavy-body acrylics and gels can hold impasto, but it often looks glossier or more uniform.</li>
<li><b>Bright, clean color.</b> Modern synthetic pigments such as phthalocyanine blues and greens and quinacridone reds are typical.</li>
<li><b>No age cracks.</b> Acrylic films rarely develop the classic craquelure of old oils. They can attract dust and feel slightly tacky in warm conditions.</li>
<li><b>The support.</b> Often a ready-made cotton canvas primed with bright white acrylic gesso and stapled to the back of the stretcher.</li>
</ol>
<h2>Look-alikes</h2>
<ul>
<li><b>Oil paint.</b> The classic confusion. Read our oil vs acrylic guide for a side-by-side comparison.</li>
<li><b>Gouache.</b> Thin acrylic on paper can look like gouache, but gouache is more velvety, very matte and reactivates with water.</li>
<li><b>Canvas prints.</b> Many mass-produced "paintings" are printed and then brushed with acrylic gel to add texture. Check smooth areas for printed dots.</li>
<li><b>Alkyds and water-mixable oils.</b> Modern fast-drying oils can resemble acrylic; a conservator can tell them apart.</li>
</ul>
<h2>Common mistakes</h2>
<ul>
<li><b>Assuming acrylic means low value.</b> Many important post-war artists worked in acrylic. Medium alone says nothing about value.</li>
<li><b>Testing with water or solvent.</b> Dry acrylic resists water, but solvents such as acetone can soften it and damage the surface. Do not test on the painting.</li>
<li><b>Varnishing at home.</b> Varnish on acrylic needs an isolation coat and the right product, or it can cloud permanently.</li>
</ul>
<h2>Caring for acrylic paintings</h2>
<p>Unvarnished acrylic surfaces stay slightly soft, especially in warm rooms, so dust and grime can become embedded. Dust gently with a soft brush, keep the painting away from radiators and direct sun, and avoid stacking canvases face to face, which can make them stick. Very cold conditions make the film brittle, so handle acrylics carefully when moving them in winter.</p>
<p>Painting Identifier can name a known acrylic work from a photo with its artist, date, medium and current location, and you can ask how the artist used the paint. For condition, value or authenticity, consult a paintings conservator or a qualified appraiser.</p>""",
    faq=[("When was acrylic paint invented?",
          "Solvent-based acrylic artists' paints appeared in the late 1940s and water-based acrylic emulsions in "
          "the mid-1950s. A painting securely dated before about 1950 will not be acrylic."),
         ("Does acrylic paint crack with age?",
          "It rarely develops the fine craquelure of old oil paintings. Cracks in acrylic usually come from "
          "impact, very thick application or extreme cold, when the film becomes brittle."),
         ("Is an acrylic painting less valuable than an oil?",
          "Not as a rule. Value depends on the artist, quality, condition and market, not on the medium alone. "
          "Ask a qualified appraiser for a valuation.")],
    related=["oil-vs-acrylic", "oil-painting", "how-old-is-my-painting"],
),
dict(
    key="watercolor", kind="k1", lang="en", path="/painting-techniques/watercolor/",
    title="Watercolor Painting: How to Recognize a Watercolor",
    desc=("How to identify a watercolor painting: transparent washes, paper showing through, blooms and soft "
          "edges. How it differs from gouache and prints, with examples."),
    h1="Watercolor: how to recognize it",
    intro=("Watercolor is finely ground pigment bound with gum arabic and applied in transparent washes, almost "
           "always on paper. Its defining feature is that the white of the paper, not white paint, provides the "
           "light in the picture."),
    facts=[("Binder", "Gum arabic, often with honey or glycerine"),
           ("Surface", "Paper, usually rag or cotton; sometimes vellum or ivory"),
           ("Look", "Transparent washes, paper glowing through, soft edges"),
           ("Drying", "Minutes; can be re-wetted later"),
           ("Used since", "Ancient; landscape watercolor flourished from the 18th century")],
    body="""<h2>How watercolor works</h2>
<p>A watercolorist lays down thin, transparent layers of color diluted with water. Light passes through the pigment, bounces off the paper and comes back to the eye, which gives watercolor its luminous, airy quality. Highlights are created by leaving the paper unpainted, by lifting color out with a damp brush or by scratching the surface. Traditional watercolorists used little or no white paint; when opaque white or opaque color is added, the result moves towards gouache, historically called <b>bodycolor</b>.</p>
<h2>How to recognize a watercolor</h2>
<ol class="checks">
<li><b>Transparency.</b> You can see the paper texture and earlier layers or pencil lines through the color.</li>
<li><b>Blooms and hard edges.</b> Where wet paint met a drying wash, it forms cauliflower-like "blooms" and dark tide lines at the edges of washes.</li>
<li><b>Granulation.</b> Some pigments, such as ultramarine and earth colors, settle into the dips of the paper and give a speckled texture.</li>
<li><b>White from the paper.</b> Sparkles on water and highlights in skies are untouched paper, not added paint.</li>
<li><b>Matte surface.</b> Watercolor has no varnish and almost no sheen. Framed works look glossy only because of the glass.</li>
<li><b>Paper cockling.</b> Thin sheets ripple where they were wetted, and the margins may show tape marks or a watermark when held to the light.</li>
</ol>
<h2>Look-alikes</h2>
<ul>
<li><b>Gouache.</b> Water-based too, but opaque and velvety, with light colors painted over dark. See our watercolor vs gouache guide.</li>
<li><b>Ink wash.</b> Monochrome washes in brown or black ink can look like watercolor; ink is usually darker and more permanent.</li>
<li><b>Prints.</b> Fine reproductions of watercolors are very convincing. Under a magnifier, look for printed dots, and check whether pencil lines and paper texture are real or part of the image.</li>
<li><b>Hand-colored prints.</b> Etchings and lithographs colored by hand with watercolor combine printed lines with real washes.</li>
</ul>
<h2>Original or reproduction?</h2>
<p>Real watercolor sits in the paper rather than on it. Tilt the sheet in raking light: the paper surface should be continuous, with pigment pooled in its dips and pencil lines visible beneath washes. A printed reproduction usually shows a regular grain of dots and the same flat surface in painted and unpainted areas.</p>
<h2>Famous examples</h2>
<p>Albrecht Dürer's <b>Young Hare</b> (1502) combines watercolor and bodycolor with astonishing detail. J. M. W. Turner used watercolor for atmospheric landscapes and color studies, and British artists such as Thomas Girtin and John Sell Cotman made it a major art form around 1800. Later in the 19th century Winslow Homer painted fresh, direct watercolors of the sea and the outdoors.</p>
<h2>Care and common mistakes</h2>
<ul>
<li><b>Hanging in sunlight.</b> Watercolor pigments in thin layers fade easily. Keep originals out of direct sun and consider UV-filtering glazing.</li>
<li><b>Acidic mounts.</b> Old wood-pulp board can turn the paper brown along the window edge (mat burn). Reframe with acid-free, conservation-grade materials.</li>
<li><b>Ignoring foxing.</b> Small brown spots are common on old paper. Paper conservators can often reduce them; do not try bleach.</li>
<li><b>Removing from the frame carelessly.</b> Old hinges and adhesive tapes can tear paper. Ask a framer or paper conservator.</li>
</ul>
<p>Painting Identifier can recognize known watercolors from a photo and tell you the artist, date, medium and where the work is now; take the photo without glass if possible to avoid reflections. For condition, value or authenticity, a paper conservator or qualified appraiser should examine the original.</p>""",
    faq=[("How do I know if my painting is a watercolor or a print?",
          "Look under magnification for printed dots, and in raking light for real paper texture, pencil "
          "lines, and pigment pooled in the paper's dips. A print shows the same flat surface everywhere."),
         ("Is watercolor always on paper?",
          "Almost always. Historically it was also used on vellum and, for portrait miniatures, on thin sheets "
          "of ivory. Watercolor grounds now exist for canvas and board too."),
         ("Why are watercolors framed under glass?",
          "Paper and thin water-based paint are fragile and cannot be varnished. Glass or acrylic glazing "
          "protects them from dust, touch and moisture; UV-filtering glazing also slows fading.")],
    related=["watercolor-vs-gouache", "gouache", "original-vs-print"],
),
dict(
    key="gouache", kind="k1", lang="en", path="/painting-techniques/gouache/",
    title="Gouache: How to Recognize Gouache Paint (Bodycolor)",
    desc=("What gouache is and how to recognize it: opaque, matte, velvety water-based paint on paper. How it "
          "differs from watercolor and acrylic, with care tips."),
    h1="Gouache: how to recognize it",
    intro=("Gouache is opaque watercolor: pigment bound in gum arabic, used with a higher pigment load and often "
           "with white or chalk added so that it covers what lies beneath. It dries to a flat, velvety, matte "
           "finish that is quite unlike the transparency of watercolor."),
    facts=[("Binder", "Gum arabic, sometimes with added white or chalk"),
           ("Surface", "Paper, card, board"),
           ("Look", "Opaque, flat, matte and velvety color"),
           ("Drying", "Minutes; re-wets with water"),
           ("Used since", "Centuries; known as bodycolor before the 19th century")],
    body="""<h2>What gouache is</h2>
<p>Opaque water-based paint has been used for centuries in manuscript illumination, portrait miniatures, Persian and Mughal painting and European landscape views, where it was usually called <b>bodycolor</b>. The French word gouache became common in the 18th and 19th centuries. In the 20th century it became the standard paint for illustrators, poster artists and designers because it reproduces well: flat, even color with no shine to cause glare.</p>
<p>Because gouache uses the same binder as watercolor, it remains soluble in water after drying. That allows corrections, but it also means the surface can be disturbed by moisture, a wet finger or careless cleaning.</p>
<h2>How to recognize gouache</h2>
<ol class="checks">
<li><b>Opacity.</b> Light colors sit cleanly on top of dark ones, and you cannot see the paper or earlier layers through the paint.</li>
<li><b>Velvety matte surface.</b> Gouache has almost no sheen. Seen at an angle, it can look slightly chalky or suede-like.</li>
<li><b>Flat color areas.</b> Large, evenly colored shapes with clean edges are typical, as in posters, illustrations and design work.</li>
<li><b>Slight color shift.</b> Light gouache colors dry a little darker, and dark colors a little lighter, than they looked when wet.</li>
<li><b>Cracking where thick.</b> Heavily applied gouache can crack or flake, especially on flexible paper.</li>
<li><b>Paper support.</b> Usually on heavy paper or illustration board, framed under glass.</li>
</ol>
<h2>Look-alikes</h2>
<ul>
<li><b>Watercolor.</b> The two are often mixed on one sheet. Transparent areas are watercolor; opaque highlights and covering layers are gouache. See our watercolor vs gouache guide.</li>
<li><b>Acrylic.</b> Matte acrylics and "acrylic gouache" look similar but form a water-resistant film with a faint plastic sheen.</li>
<li><b>Tempera.</b> Egg tempera is also matte and opaque but builds form with fine hatched strokes, usually on a gessoed panel rather than paper.</li>
<li><b>Screenprints and posters.</b> Flat color can be printed. Check for ink lying perfectly evenly, registration marks and dots in any gradients.</li>
</ul>
<h2>How gouache ages</h2>
<p>Well-kept gouaches can look almost new after centuries, but thick passages may develop fine cracks or lose small flakes, particularly where the paper has been flexed. White areas made with lead white can darken, and some early synthetic colors used for commercial art have faded. These changes are best assessed by a paper conservator.</p>
<h2>Famous examples</h2>
<p>Albrecht Dürer's <b>Great Piece of Turf</b> (1503) combines watercolor and bodycolor. Mughal court paintings of the 16th and 17th centuries were made in opaque watercolor on paper. In 18th-century Naples, view painters produced countless gouaches of Vesuvius erupting for Grand Tour travellers, and many still turn up in family collections today.</p>
<h2>Care and common mistakes</h2>
<ul>
<li><b>Moisture.</b> Never wipe gouache with a damp cloth: the paint will dissolve or smear. Keep it out of bathrooms and damp rooms.</li>
<li><b>Touching the surface.</b> Thick gouache can powder or flake. Keep it behind glass with a mount so the paint does not touch the glazing.</li>
<li><b>Light.</b> Some gouache pigments, particularly older dyes used for design work, fade quickly. Avoid direct sun.</li>
</ul>
<p>With Painting Identifier you can photograph a gouache and ask what the medium is, who made it and when, and follow up with questions about the technique. For value, authenticity or treatment of flaking paint, consult a qualified appraiser or paper conservator.</p>""",
    faq=[("Is gouache the same as watercolor?",
          "Both use gum arabic as a binder, but gouache has more pigment and often added white, so it is opaque "
          "and matte. Watercolor is transparent and lets the paper show through."),
         ("Is gouache waterproof when dry?",
          "No. Traditional gouache re-dissolves with water, which is why gouache works must be kept dry and "
          "never cleaned with a damp cloth. Acrylic gouache is the water-resistant exception."),
         ("What is bodycolor?",
          "Bodycolor is the older English term for opaque water-based paint, used in catalogs and museum "
          "labels for works that today we would usually call gouache.")],
    related=["watercolor-vs-gouache", "watercolor", "tempera"],
),
dict(
    key="tempera", kind="k1", lang="en", path="/painting-techniques/tempera/",
    title="Egg Tempera Painting: How to Recognize Tempera",
    desc=("How to recognize egg tempera: matte, luminous color in fine hatched strokes on a gessoed wooden "
          "panel, often with gold leaf. History, examples and look-alikes."),
    h1="Egg tempera: how to recognize it",
    intro=("Egg tempera is pigment bound with egg yolk and thinned with water, the main panel-painting medium in "
           "Europe before oil took over. It dries in seconds, so painters built forms from many tiny strokes "
           "instead of blending."),
    facts=[("Binder", "Egg yolk with water"),
           ("Surface", "Wooden panel prepared with gesso (chalk or gypsum in animal glue)"),
           ("Look", "Matte to soft satin, clear color, fine hatched strokes"),
           ("Drying", "Seconds to minutes; hardens over months"),
           ("Used since", "Main European panel medium c. 1200 to 1500")],
    body="""<h2>How tempera was made</h2>
<p>A medieval or early Renaissance panel was a piece of joinery before it was a painting. Carpenters glued planks of poplar (in Italy) or oak (in Northern Europe), and the painter covered them with several layers of <b>gesso</b>, a white ground of gypsum or chalk in animal glue, scraped perfectly smooth. Areas meant for gold were coated with red or ochre clay called <b>bole</b> and covered with gold leaf, then burnished and often decorated with punched patterns. The painting itself was done in egg tempera, with flesh tones traditionally underpainted in green earth.</p>
<p>Because tempera dries almost instantly, smooth gradations had to be built from thousands of short parallel or cross-hatched strokes. The result is luminous, precise and slightly cool, with a soft matte to satin surface when unvarnished.</p>
<h2>How to recognize tempera</h2>
<ol class="checks">
<li><b>Hatched strokes.</b> Under magnification, faces and draperies are modelled with fine lines rather than blended paint.</li>
<li><b>Wooden panel and gesso.</b> Thick, often heavy panels; look at the edges for the white ground and at the back for old wood, battens or worm holes.</li>
<li><b>Gold.</b> Gold-leaf backgrounds, haloes with punched or incised patterns and gilded frames carved from the same panel are typical of altarpieces.</li>
<li><b>Greenish flesh.</b> Where upper layers have worn thin, the green earth underpainting can show through skin tones.</li>
<li><b>Fine, even craquelure.</b> Old panels develop cracks that often follow the wood grain.</li>
<li><b>Matte, clear color.</b> Without later varnish, tempera is less glossy and less deep in the darks than oil.</li>
</ol>
<h2>Look-alikes</h2>
<ul>
<li><b>Oil on panel.</b> Late 15th-century painters often began in tempera and finished with oil glazes. Blended transitions and deep, glossy shadows suggest oil.</li>
<li><b>Gouache.</b> Also matte and opaque, but usually on paper and without the hatched build-up.</li>
<li><b>Modern icons and copies.</b> Icons are still painted in egg tempera on gessoed panels today, and many old-looking icons are recent. Age must be judged from the wood, construction and condition, not from style.</li>
<li><b>Prints on panel.</b> Reproductions of Gothic altarpieces are sometimes mounted on wood with gold-colored backgrounds; look for printed dots and the lack of real gesso.</li>
</ul>
<h2>Famous examples</h2>
<p>Duccio's <b>Maestà</b> (1308 to 1311) for Siena Cathedral and Giotto's panel paintings show the classic gold-ground style. Fra Angelico and Piero della Francesca used tempera for luminous altarpieces. Sandro Botticelli's <b>The Birth of Venus</b> (c. 1484 to 1486) is tempera on canvas, unusual for its time, and his <b>Primavera</b> is tempera on panel. Bruegel's <b>Tower of Babel</b>, by contrast, is oil on oak panel, a good example of the later shift to oil.</p>
<h2>Care and common mistakes</h2>
<ul>
<li><b>Moving panels between climates.</b> Wood swells and shrinks with humidity, which can split panels and lift paint. Keep relative humidity stable.</li>
<li><b>Touching gold leaf.</b> Burnished gold is extremely thin and easily rubbed away.</li>
<li><b>Assuming an icon is old.</b> Get an expert opinion before buying or insuring an "antique" icon.</li>
</ul>
<p>Painting Identifier can recognize well-known tempera works and give you the artist, date, medium and present location, and you can ask why the artist used tempera. For dating a panel, value or treatment, consult a qualified appraiser or a panel paintings conservator.</p>""",
    faq=[("What is the difference between tempera and oil?",
          "Tempera uses egg yolk and dries in seconds, so forms are built with fine hatched strokes and the "
          "surface is fairly matte. Oil dries slowly, allowing smooth blending, glazes and glossy depth."),
         ("Is tempera paint still used?",
          "Yes. Egg tempera is still the traditional medium for Orthodox icons, and some modern artists use it. "
          "Inexpensive school paint sold as 'tempera' is a different poster paint, not egg tempera."),
         ("How can I tell if an icon is old?",
          "Style is not enough, because traditional styles are still painted today. Experts examine the wood, "
          "construction, gesso, pigments, wear and later repairs. Ask a qualified specialist.")],
    related=["oil-painting", "fresco", "how-old-is-my-painting"],
),
dict(
    key="fresco", kind="k1", lang="en", path="/painting-techniques/fresco/",
    title="Fresco Painting: Buon Fresco, Secco and How to Spot Them",
    desc=("What fresco is and how to recognize it: pigment painted into wet lime plaster in daily sections. "
          "True fresco vs secco, famous cycles and detached frescoes."),
    h1="Fresco: how to recognize wall painting",
    intro=("In true fresco, pigments mixed with water are painted onto fresh, wet lime plaster, and as the plaster "
           "sets the color becomes part of the wall. It is the great technique of Italian mural painting, from "
           "Giotto to Michelangelo and Tiepolo."),
    facts=[("Binder", "Lime plaster itself (calcium carbonate forms as it sets)"),
           ("Surface", "Wall or ceiling plaster"),
           ("Look", "Matte, chalky, slightly granular color; visible joins"),
           ("Drying", "Must be painted while plaster is wet, within hours"),
           ("Used since", "Ancient; peak in Italy c. 1300 to 1750")],
    body="""<h2>How fresco works</h2>
<p>In <b>buon fresco</b> (true fresco), the painter applies a final, smooth layer of lime plaster called the <b>intonaco</b> only over the area that can be finished that day. Pigments ground in water are brushed into the wet plaster. As the lime reacts with carbon dioxide in the air, it forms a crystalline skin of calcium carbonate that locks the color into the wall. Each day's section is called a <b>giornata</b>, and its edges can often be seen as fine seams in the plaster, sometimes following the outline of a figure.</p>
<p>Compositions were transferred from full-size drawings called <b>cartoons</b>, either by pricking holes along the lines and dusting charcoal through them (<b>spolvero</b>) or by pressing a stylus along the lines to incise them into the soft plaster. Details and colors that could not survive in lime, such as some blues and greens, were added later on dry plaster with a binder: this is <b>fresco secco</b>, and it flakes much more easily.</p>
<h2>How to recognize fresco</h2>
<ol class="checks">
<li><b>On or from a wall.</b> Fresco is architecture: chapels, churches, palaces and villas. A movable fresco is almost always a fragment that was detached from a wall.</li>
<li><b>Giornate seams.</b> Fine joins in the plaster mark the day's work.</li>
<li><b>Incised lines or pounce dots.</b> Look in raking light for lines pressed into the plaster or rows of tiny charcoal dots.</li>
<li><b>Matte, slightly chalky color.</b> No varnish, no gloss, with a soft granular surface.</li>
<li><b>Losses in secco passages.</b> Areas painted dry, such as skies in azurite, are often worn away while the true fresco around them survives.</li>
</ol>
<h2>Look-alikes and detached frescoes</h2>
<p>Leonardo da Vinci's <b>Last Supper</b> (1495 to 1498) is often called a fresco but is not: he painted in tempera and oil on dry plaster, which is why it began deteriorating within decades. Many 19th-century murals were painted in oil or in "spirit fresco" on dry walls. From the 18th century onward, restorers learned to detach frescoes using the <b>stacco</b> (removing the plaster) and <b>strappo</b> (lifting only the paint layer with glued cloth) methods, then mounting them on canvas or panels. Fragments like these appear in museums and occasionally on the market, where provenance and export laws are critical. Decorative "fresco-style" prints on textured plaster or canvas are far more common in homes.</p>
<h2>Famous examples</h2>
<p>Giotto's cycle in the <b>Scrovegni Chapel</b> in Padua (c. 1305), Masaccio's frescoes in the Brancacci Chapel in Florence, Michelangelo's <b>Sistine Chapel ceiling</b> (1508 to 1512), Raphael's <b>School of Athens</b> in the Vatican and Giovanni Battista Tiepolo's ceiling at the Würzburg Residence are the classic examples. Earlier wall paintings at Pompeii use related lime-based techniques.</p>
<h2>Common mistakes</h2>
<ul>
<li><b>Calling every old wall painting a fresco.</b> Many are secco, tempera or oil on plaster.</li>
<li><b>Buying a detached fragment without documents.</b> Wall paintings are often cultural heritage protected by law. Check provenance and export papers carefully.</li>
<li><b>Cleaning plaster.</b> Water and household cleaners can move soluble salts and damage the paint. Murals need a specialist conservator.</li>
</ul>
<p>Painting Identifier works well with famous frescoes: photograph a section and the app tells you the artist, date, medium, place and history, and you can ask about the scene or the figures. For any fragment you own, consult a qualified wall-paintings conservator and an appraiser.</p>""",
    faq=[("What is the difference between fresco and secco?",
          "Buon fresco is painted into wet lime plaster, so the color binds with the wall as it sets. Secco is "
          "painted on dry plaster with a binder such as egg or glue, and is much more prone to flaking."),
         ("Is the Last Supper a fresco?",
          "Not a true fresco. Leonardo painted it with tempera and oil on a dry wall preparation so he could work "
          "slowly, and that experiment is the main reason it deteriorated so quickly."),
         ("Can a fresco be moved?",
          "Yes, with specialist methods called stacco and strappo that detach the plaster or the paint layer and "
          "transfer it to a new support. It is skilled conservation work, not a DIY task.")],
    related=["tempera", "how-to-identify-a-painting", "painting-provenance"],
),
dict(
    key="pastel", kind="k1", lang="en", path="/painting-techniques/pastel/",
    title="Pastel Painting: How to Recognize Soft and Oil Pastel",
    desc=("How to recognize a pastel: powdery, chalk-like strokes of pure color on toned paper, framed under "
          "glass. Soft vs oil pastel, famous artists and safe care."),
    h1="Pastel: how to recognize it",
    intro=("Soft pastel is almost pure powdered pigment pressed into sticks with a tiny amount of binder, so the "
           "color sits on the paper as loose dust. That makes pastels brilliant in color and extremely fragile "
           "to touch."),
    facts=[("Binder", "Very little: gum tragacanth or methyl cellulose (soft pastel)"),
           ("Surface", "Toothy or toned paper, sanded paper, board, vellum"),
           ("Look", "Powdery, velvety strokes of pure color; no gloss"),
           ("Drying", "No drying; color stays loose unless fixed"),
           ("Used since", "Popular from the 18th century; oil pastel from the 20th")],
    body="""<h2>What pastel is</h2>
<p>A pastel is a stick of pigment mixed with a filler such as chalk and just enough binder to hold its shape. When it is drawn across paper with a slightly rough surface, or "tooth", particles of color catch in the fibres. Because there is no liquid medium, the color does not change as it dries, and pastels keep remarkably fresh, bright color for centuries if they are protected from touch, vibration and light.</p>
<p>Pastel portraiture became fashionable in the 18th century with Rosalba Carriera in Venice and Maurice-Quentin de La Tour and Jean-Baptiste Perronneau in Paris. In the 19th century Edgar Degas transformed the medium, layering pastel with fixative and combining it with other media, and Mary Cassatt used it for her mothers and children. <b>Oil pastel</b>, a different product made with oil and wax, became widely available in the 20th century; it is greasy rather than powdery.</p>
<h2>How to recognize a pastel</h2>
<ol class="checks">
<li><b>Powdery strokes.</b> Seen at an angle, the color has a dry, velvety bloom with no sheen, often with the paper texture breaking through the strokes.</li>
<li><b>Visible line.</b> Even in finished portraits you can usually see the direction of individual strokes, hatching and blending done with the finger or a stump.</li>
<li><b>Toned paper.</b> Pastellists often worked on blue, grey, buff or brown paper, and the paper color shows between strokes.</li>
<li><b>Framed under glass with a spacer.</b> Pastels cannot be varnished. A gap between glass and surface keeps the pigment from transferring.</li>
<li><b>Dust in the frame.</b> A faint line of colored powder on the bottom edge of the mount is a classic sign of a real pastel.</li>
<li><b>Oil pastel.</b> Waxy, slightly glossy, smeared strokes that do not powder.</li>
</ol>
<h2>Look-alikes</h2>
<ul>
<li><b>Gouache.</b> Also matte and opaque, but laid on with a brush, so it forms continuous films rather than separate grainy strokes.</li>
<li><b>Colored chalk and crayon drawings.</b> Red chalk and chalk drawings use similar materials; the difference is mostly extent and finish.</li>
<li><b>Prints.</b> Reproductions of Degas and Cassatt pastels are common. Under magnification a print shows dots and has no loose particles.</li>
<li><b>Mixed media.</b> Munch's 1893 <b>The Scream</b> combines tempera and crayon on cardboard, and many artists mixed pastel with gouache or charcoal.</li>
</ul>
<h2>Famous examples</h2>
<p>Rosalba Carriera's portraits, Jean-Étienne Liotard's <b>The Chocolate Girl</b> (c. 1744), Jean-Siméon Chardin's late self-portraits, and Degas's dancers and bathers from the 1870s to the 1890s are among the best-known pastels in public collections.</p>
<h2>Care and common mistakes</h2>
<ul>
<li><b>Touching or wiping.</b> Even a fingertip can remove pigment. Never wipe the surface.</li>
<li><b>Using acrylic glazing carelessly.</b> Plastic glazing can build up static that pulls pigment off the paper. Conservators usually prefer glass for pastels.</li>
<li><b>Spraying fixative.</b> Fixative darkens colors and changes the surface. Do not apply it to an old pastel.</li>
<li><b>Shipping without care.</b> Vibration loosens particles. Transport pastels face up, flat and well cushioned.</li>
</ul>
<p>To photograph a pastel for Painting Identifier, avoid flash and reflections on the glass; the app can then name a known work and give its artist, date, medium and location, and you can ask about the technique. For condition, value or attribution, consult a paper conservator or a qualified appraiser.</p>""",
    faq=[("Is a pastel a painting or a drawing?",
          "Both terms are used. Museums usually catalog pastels with drawings and works on paper, but a "
          "fully worked pastel that covers the whole sheet is often called a pastel painting."),
         ("What is the difference between soft pastel and oil pastel?",
          "Soft pastel is powdery pigment with very little binder and smudges easily. Oil pastel is bound with "
          "oil and wax, feels greasy and leaves smooth, slightly glossy strokes."),
         ("Why is there colored dust inside my picture frame?",
          "Loose pastel particles fall from the surface over time, especially with vibration. A little dust is "
          "normal, but a lot may mean the work needs a paper conservator's attention.")],
    related=["gouache", "watercolor", "painting-care-and-cleaning"],
),
dict(
    key="ink-painting", kind="k1", lang="en", path="/painting-techniques/ink-painting/",
    title="Ink Painting: How to Recognize East Asian Ink Wash Art",
    desc=("How to recognize ink painting and ink wash: brush and ink on paper or silk, seals, scroll mounts and "
          "tonal washes. Painted vs printed scrolls, with examples."),
    h1="Ink painting: how to recognize it",
    intro=("Ink painting uses a brush and ink, usually made from soot bound with animal glue, to create everything "
           "from crisp calligraphic lines to soft, misty washes. It is central to the painting traditions of "
           "China, Korea and Japan and was also used for wash drawings in Europe."),
    facts=[("Binder", "Animal glue in ink sticks (soot or carbon black)"),
           ("Surface", "Paper (rice or mulberry paper), silk"),
           ("Look", "Black to pale grey tones, expressive brush lines, washes"),
           ("Drying", "Fast; ink is absorbed into the fibres"),
           ("Used since", "Over 1,000 years in East Asian painting")],
    body="""<h2>How ink painting works</h2>
<p>In the East Asian tradition, a solid ink stick made of pine or oil soot and animal glue is ground with water on an inkstone. By varying the amount of water, the speed and pressure of the brush and the amount of ink in it, the painter can produce dozens of tones from glossy black to the faintest grey. Absorbent paper takes in the ink immediately, so mistakes cannot be painted over: the confidence of each stroke is part of the art. Chinese ink wash is often called <b>shuimo</b>, and the Japanese tradition <b>suiboku-ga</b> or <b>sumi-e</b>. Light color is sometimes added with mineral or plant pigments.</p>
<h2>How to recognize an ink painting</h2>
<ol class="checks">
<li><b>Varied tones within a stroke.</b> A single brushstroke changes from dark to pale and from wet to "dry brush", with streaks where the bristles separated.</li>
<li><b>Ink soaked into the fibres.</b> Look at the back or hold the sheet to the light: hand-painted ink penetrates the paper, while printed ink usually sits on the surface.</li>
<li><b>Seals.</b> Red seal impressions from the artist and from later collectors are common. Real seals show uneven ink, slight bleeding and a raised feel under raking light.</li>
<li><b>Mounting.</b> Hanging scrolls, handscrolls, album leaves and folding screens with silk borders and wooden rollers are traditional formats.</li>
<li><b>Inscriptions.</b> Many paintings carry poems, dedications or dates in calligraphy, often written by the painter.</li>
</ol>
<h2>Look-alikes</h2>
<ul>
<li><b>Woodblock prints.</b> Japanese ukiyo-e prints have crisp, carved lines, flat color areas and often the wood grain or embossing. They are original prints, not paintings.</li>
<li><b>Collotypes and modern reproductions.</b> High-quality reproductions of famous scrolls were made in large numbers in the 20th century, sometimes with hand-applied seals. Under magnification a collotype shows a fine, wormlike grain rather than brushwork.</li>
<li><b>Later copies.</b> Copying old masters was an honored practice in China and Japan, so many paintings in an old style are respectful later copies. Dates and signatures alone are not enough.</li>
<li><b>Western ink wash drawings.</b> Rembrandt and Claude Lorrain made brown ink wash drawings with a pen and brush; these are cataloged as drawings.</li>
</ul>
<h2>Famous examples</h2>
<p>Muqi's <b>Six Persimmons</b> (13th century), Sesshū Tōyō's landscapes in 15th-century Japan and Hasegawa Tōhaku's <b>Pine Trees</b> screens (late 16th century) are celebrated examples of ink wash painting, along with Song dynasty landscapes by artists such as Fan Kuan and Guo Xi.</p>
<h2>Common mistakes</h2>
<ul>
<li><b>Trusting a famous name in the inscription.</b> Signatures and seals of celebrated painters were widely copied. Attribution needs a specialist in Asian art.</li>
<li><b>Unrolling scrolls carelessly.</b> Old silk and paper crack along the roll. Unroll slowly on a clean, flat surface and do not leave scrolls hanging for months.</li>
<li><b>Flattening or washing paper.</b> Mounting and cleaning are specialist tasks done by trained scroll mounters and conservators.</li>
</ul>
<p>Painting Identifier can help with famous works and give you the artist, date, medium and current location; you can also ask follow-up questions about the subject or the inscription. For attribution, translation of seals and value, consult a specialist in East Asian painting and a qualified appraiser.</p>""",
    faq=[("How can I tell a hand-painted scroll from a print?",
          "Look for ink that soaks into the paper and shows through on the back, varied tones inside each "
          "brushstroke, and seals with uneven ink. Prints show dots or a fine grain under magnification."),
         ("What do the red seals on an ink painting mean?",
          "They may belong to the artist, to people who inscribed the work, or to later collectors. They can "
          "help trace history, but they are often copied, so a specialist should read them."),
         ("Is sumi-e the same as Chinese ink painting?",
          "Sumi-e is the Japanese term for ink painting, which developed from Chinese ink painting brought to "
          "Japan with Zen Buddhism. The materials are similar; styles and subjects differ.")],
    related=["watercolor", "find-the-artist-signature", "original-vs-print"],
),
dict(
    key="oil-vs-acrylic", kind="k1", lang="en", path="/painting-techniques/oil-vs-acrylic/",
    title="Oil vs Acrylic Paint: How to Tell the Difference",
    desc=("Is it oil or acrylic? Compare sheen, texture, blending, drying, cracks, smell and dating clues. A "
          "side-by-side table and safe checks for paintings you own."),
    h1="Oil vs acrylic: how to tell them apart",
    intro=("Finished oil and acrylic paintings can look remarkably alike, especially on modern canvases. Several "
           "small clues, taken together, usually point one way, and the date of the painting can settle the "
           "question outright."),
    facts=[("Oil binder", "Drying oil, cures by oxidation"),
           ("Acrylic binder", "Polymer emulsion, dries by evaporation"),
           ("Oil look", "Depth, soft blending, varied gloss"),
           ("Acrylic look", "Crisp edges, even satin or matte sheen"),
           ("Dating clue", "No artists' acrylics before about 1950")],
    body="""<h2>Start with the date</h2>
<p>Water-based acrylic paint reached artists in the mid-1950s, after solvent-based acrylic resin paints in the late 1940s. If a painting can be securely dated earlier than that, by a dated label, an exhibition record or its history in your family, it is not acrylic. Conversely, an "old" painting that turns out to be acrylic is a later work. For paintings from the 1960s onward, both media are equally likely.</p>
<h2>Side-by-side comparison</h2>
<div class="table-scroll"><table>
<thead><tr><th>Clue</th><th>Oil</th><th>Acrylic</th></tr></thead>
<tbody>
<tr><td>Sheen</td><td>Satin to high gloss, often uneven; deep in the darks</td><td>Even satin or matte, sometimes slightly plastic</td></tr>
<tr><td>Blending</td><td>Smooth wet-in-wet transitions and soft edges</td><td>Harder edges, flat areas, blending by layering</td></tr>
<tr><td>Impasto</td><td>Soft, rounded ridges with bristle marks</td><td>Sharper, rubbery peaks; gels look glassy</td></tr>
<tr><td>Glazes</td><td>Rich transparent layers that glow</td><td>Possible, but usually thinner and cooler</td></tr>
<tr><td>Cracks</td><td>Fine craquelure with age; drying cracks in thick areas</td><td>Rarely cracks; can crack in cold or when very thick</td></tr>
<tr><td>Yellowing</td><td>Varnish and oil can yellow</td><td>Does not yellow noticeably</td></tr>
<tr><td>Back of canvas</td><td>Oil can stain unprimed fabric brownish</td><td>Usually clean, with bright white acrylic gesso</td></tr>
<tr><td>Feel and smell</td><td>Hard, slightly glassy surface; fresh oils smell of linseed</td><td>Can feel slightly tacky in warmth; attracts dust</td></tr>
</tbody></table></div>
<h2>Safe checks you can do</h2>
<ol class="checks">
<li><b>Raking light.</b> Light the surface from a low angle and look at the ridges of thick strokes. Soft and buttery suggests oil; crisp and set suggests acrylic.</li>
<li><b>Edges.</b> Look at the tacking margins of the canvas. Acrylic painters often let the paint run around the edges of a stapled, gallery-wrapped canvas; oil painters more often framed the work.</li>
<li><b>Shadows.</b> Dark areas that look deep and jewel-like point to oil; dark areas that look flat and slightly dull point to acrylic.</li>
<li><b>The back.</b> Canvas manufacturer stamps, labels and the stretcher can help date the work.</li>
<li><b>Magnification.</b> Rule out a print before anything else: look for printed dots in smooth areas.</li>
</ol>
<h2>What not to do</h2>
<p>You may read online that you can tell oil from acrylic by rubbing a hidden corner with alcohol or acetone. Do not try it. Solvents can soften acrylic, strip varnish, dissolve retouching and leave a permanent mark on either medium. Conservators can do microscopic sampling or non-invasive analysis such as infrared spectroscopy when the answer really matters.</p>
<h2>Mixed and hybrid paintings</h2>
<p>Many modern artists combine the two: an acrylic underpainting to block in the composition quickly, followed by oil layers on top. Others use alkyd paints, which dry faster than oil but behave like it, or water-mixable oils. In such cases the visible surface will look like oil while the lower layers are acrylic, and only a conservator can map the layers.</p>
<h2>Why it matters</h2>
<p>The medium affects how a painting should be cleaned, varnished, stored and insured, and it is one of the first facts in any catalog entry. It can also expose a mismatch: an acrylic "19th-century" landscape is a later copy, whatever the signature says.</p>
<p>If the painting is a known work, Painting Identifier can tell you the medium along with the artist, date and current location, and you can ask a follow-up question. For your own painting, consider the clues above together, and for authenticity or value ask a paintings conservator or a qualified appraiser.</p>""",
    faq=[("Can you paint oil over acrylic?",
          "Yes, oil can go over a dry acrylic ground or underpainting, and many artists work that way. Acrylic "
          "should not be painted over oil, because it will not adhere reliably."),
         ("Which lasts longer, oil or acrylic?",
          "Oil has a track record of more than 500 years. Acrylic has only about 70 years of history but is "
          "flexible and does not yellow. Both last well when properly made and cared for."),
         ("Is there a simple test to tell oil from acrylic?",
          "There is no safe home test. Compare sheen, texture, blending, cracks and the date together, and leave "
          "solvent or lab tests to a conservator.")],
    related=["oil-painting", "acrylic-painting", "how-old-is-my-painting"],
),
dict(
    key="watercolor-vs-gouache", kind="k1", lang="en", path="/painting-techniques/watercolor-vs-gouache/",
    title="Watercolor vs Gouache: How to Tell the Difference",
    desc=("Watercolor or gouache? Compare transparency, sheen, whites, color shifts and texture. A side-by-side "
          "table, mixed-media tips and how to check a work on paper."),
    h1="Watercolor vs gouache: how to tell them apart",
    intro=("Watercolor and gouache share the same binder, gum arabic, and are often used on the same sheet. The "
           "difference is opacity: watercolor lets the paper glow through, while gouache covers it."),
    facts=[("Shared binder", "Gum arabic"),
           ("Watercolor", "Transparent, paper provides the whites"),
           ("Gouache", "Opaque, white paint provides the highlights"),
           ("Surface", "Both mainly on paper or board"),
           ("Water", "Both re-dissolve when wet")],
    body="""<h2>The key test: can you see the paper?</h2>
<p>Look at any area of color, ideally with a magnifier and in light from the side. If you can see the paper texture, pencil lines or earlier layers through the paint, it is watercolor. If the paint forms an opaque skin that hides everything beneath it, it is gouache. Then look at the brightest whites: in a pure watercolor they are bare paper; in gouache, and in watercolor with gouache highlights, they are white paint sitting on top of the surface.</p>
<h2>Side-by-side comparison</h2>
<div class="table-scroll"><table>
<thead><tr><th>Clue</th><th>Watercolor</th><th>Gouache</th></tr></thead>
<tbody>
<tr><td>Transparency</td><td>Transparent; paper glows through</td><td>Opaque; covers paper and lower layers</td></tr>
<tr><td>Whites</td><td>Unpainted paper or lifted color</td><td>White paint applied on top</td></tr>
<tr><td>Surface</td><td>Very matte, paper texture visible</td><td>Matte and velvety, slightly chalky</td></tr>
<tr><td>Edges</td><td>Soft blends, blooms, tide lines</td><td>Clean, flat shapes and crisp edges</td></tr>
<tr><td>Light over dark</td><td>Not possible</td><td>Easy: pale colors cover dark</td></tr>
<tr><td>Thickness</td><td>Stains into paper</td><td>A thin layer of paint on top; can crack if thick</td></tr>
<tr><td>Typical uses</td><td>Landscapes, studies, botanical work</td><td>Illustration, posters, design, miniatures, views</td></tr>
</tbody></table></div>
<h2>Mixed media is normal</h2>
<p>Historically, many works on paper used both. 18th- and 19th-century landscapes often combine transparent washes with opaque white for clouds, foam or highlights; catalogs describe these as "watercolor heightened with bodycolor" or "watercolor and gouache". Albrecht Dürer's studies of animals and plants mix the two, and Turner used bodycolor on colored paper for many of his travel sketches. When cataloging your own work, it is perfectly correct to call it mixed.</p>
<h2>Other clues</h2>
<ul>
<li><b>Color shift.</b> Gouache dries noticeably different from its wet appearance: lights darker, darks lighter. Watercolor simply becomes paler as it dries.</li>
<li><b>Paper color.</b> Gouache was often used on tinted or dark paper, which would make watercolor almost invisible.</li>
<li><b>Damage.</b> Gouache cracks, flakes or rubs off in thick areas; watercolor fades but rarely flakes.</li>
<li><b>Acrylic.</b> If the paint looks like gouache but has a faint plastic sheen, it may be acrylic or acrylic gouache, which is water-resistant once dry.</li>
</ul>
<h2>A quick routine</h2>
<ol class="checks">
<li>Look at the whitest areas: bare paper or white paint on top?</li>
<li>Find an area where a light color overlaps a dark one: can the dark show through?</li>
<li>Tilt the sheet: is the paint flat and velvety, or does the paper texture read through the color?</li>
<li>Check the paper color: tinted or dark paper suggests gouache or bodycolor.</li>
</ol>
<h2>Do not test with water</h2>
<p>Both media re-dissolve with water, so a damp cotton bud "test" will damage the work and tells you little. Rely on looking.</p>
<h2>Is it a print?</h2>
<p>Before comparing media, make sure it is painted at all, because a print can imitate either one convincingly. High-quality reproductions of watercolors and gouaches are common. Under magnification, check for printed dots, and in raking light look for real paper texture and pencil lines.</p>
<p>Painting Identifier can tell you the medium of a known work along with the artist, date and current location, and you can ask follow-up questions about technique. For condition, value or authenticity, consult a paper conservator or a qualified appraiser.</p>""",
    faq=[("Can you use watercolor and gouache together?",
          "Yes, it is a long tradition. Transparent watercolor washes with opaque gouache highlights are "
          "common, and catalogs describe such works as watercolor heightened with bodycolor."),
         ("Is gouache just watercolor with white added?",
          "Partly. Gouache has a higher pigment concentration and sometimes white or chalk fillers. Adding "
          "Chinese white to watercolor gives a similar opaque effect."),
         ("Which fades faster, watercolor or gouache?",
          "Both can fade in strong light, but thin watercolor washes show fading sooner because there is so "
          "little pigment. Keep both out of direct sunlight.")],
    related=["watercolor", "gouache", "original-vs-print"],
),
dict(
    key="original-vs-print", kind="k2", lang="en", path="/is-it-original/original-vs-print/",
    title="Is My Painting an Original or a Print? How to Tell",
    desc='How to tell if a painting is original or a print: raking light, magnifier dot patterns, edges, signatures, edition numbers, the back and tricky look-alikes.',
    h1="Original or print? How to tell at home",
    intro=("Most framed pictures in homes are reproductions, and modern printing can be very convincing. A flashlight, "
           "a magnifier and ten minutes of careful looking will usually tell you which you have."),
    facts=[("Tools", "Flashlight or phone light, magnifier or phone macro, soft gloves"),
           ("Time", "10 to 15 minutes"),
           ("Key clue", "Printed dot patterns under magnification"),
           ("Next step", "Appraiser or conservator if it looks original")],
    body="""<h2>Step 1: look under magnification</h2>
<p>This is the most reliable home test. Use a 10x jeweller's loupe, a magnifying glass or your phone's macro mode, and look at smooth, pale areas such as sky or skin.</p>
<ul>
<li><b>Rosettes of dots</b> in cyan, magenta, yellow and black mean an offset lithograph or photomechanical print, the kind used for posters and books.</li>
<li><b>A fine, random spray of dots</b> means an inkjet print, including the higher-quality prints sold as giclées.</li>
<li><b>Continuous strokes</b>, with colors mixed inside a stroke, bristle marks, drips and trapped dust, mean paint applied by hand.</li>
</ul>
<h2>Step 2: use raking light</h2>
<p>Hold a flashlight almost flat against the surface. Real brushwork casts small shadows that follow the forms in the image: a stroke shaping a cloud, a ridge along an arm. Many reproductions are printed on canvas and then brushed with clear gel to fake texture. That texture looks random, glossy and unrelated to what is painted underneath, and the printed dots stay visible between the ridges.</p>
<h2>Step 3: check the edges and the signature</h2>
<p>On a canvas, look at the sides. A hand-painted canvas often shows paint lapping over the edge, uneven coverage, bare primed fabric or old tack holes. A printed canvas often has a clean, cut-off image or a mirrored strip of the picture wrapped around the edge. A signature on an original sits in paint, sometimes with texture; on a print it is part of the flat image, with the same dots as everything else.</p>
<h2>Step 4: look for edition marks</h2>
<p>A pencil number such as <b>25/200</b>, the letters <b>AP</b> (artist's proof), a blind stamp embossed in the margin, or words like "giclée", "limited edition" or a publisher's name tell you it is a print. A certificate of authenticity from a gallery for a canvas "edition" also means a print.</p>
<h2>Step 5: turn it over</h2>
<p>Old canvas is darker, softer and often has stains, labels and inscriptions. A brand-new, bright white canvas, a cardboard backing with a printed barcode or a stapled hanging kit suggests a modern product. Our guide to the back of a painting explains what common marks mean.</p>
<h2>Tricky cases</h2>
<ul>
<li><b>Hand-embellished prints.</b> A printed image with real paint added on top. Look for dots in unpainted areas.</li>
<li><b>Oleographs.</b> 19th-century chromolithographs varnished and embossed with canvas texture to imitate oil paintings. Very common in old frames; the paper base and dots give them away.</li>
<li><b>Original prints.</b> Etchings, engravings, woodcuts, lithographs and screenprints made by or under the artist are originals, not reproductions. Etched lines are slightly raised and may sit in a plate mark pressed into the paper.</li>
<li><b>Hand-painted copies.</b> Studio copies of famous paintings are real paint but not the original work. Several clues, such as size, modern materials and the lack of history, usually reveal them.</li>
<li><b>Paint-by-number and workshop paintings.</b> Hand-painted, but made from a printed outline or in decorative production; the outlines or repetitive style can show.</li>
</ul>
<h2>What this does not tell you</h2>
<p>Finding real paint means the painting was made by hand. It does not tell you who painted it, when, or what it is worth. Painting Identifier can help with the next step: photograph the work and the app suggests the artist, date, medium and period, or recognizes a famous composition, so you know if you are looking at a copy of a known work. It does not authenticate paintings. For attribution and value, take the work to a qualified appraiser, an auction house specialist or a paintings conservator.</p>""",
    faq=[("How can I tell if a painting is real without a magnifier?",
          "Use your phone camera zoomed in as far as possible, or the macro mode, on a smooth area. Combine it "
          "with raking light from a flashlight to check whether the texture follows the image."),
         ("Can a print be on canvas?",
          "Yes. Canvas giclées and canvas transfers are printed directly onto canvas and stretched like a "
          "painting, sometimes with added brushstrokes. Look for dots in smooth areas."),
         ("Is an original print the same as a reproduction?",
          "No. An original print is made by the artist or under their supervision as a print, such as an "
          "etching or lithograph. A reproduction is a copy of a work originally made in another medium."),
         ("What should I do if I think it is an original?",
          "Photograph the front, back, signature and any labels, avoid cleaning it, and consult a qualified "
          "appraiser or an auction house specialist.")],
    related=["giclee-and-reproductions", "find-the-artist-signature", "back-of-the-painting"],
),
dict(
    key="giclee-and-reproductions", kind="k2", lang="en", path="/is-it-original/giclee-and-reproductions/",
    title="What Is a Giclée? Giclée Prints and Reproductions Explained",
    desc=("Giclée meaning explained: an inkjet print on paper or canvas. How giclées, oleographs, canvas transfers "
          "and embellished prints differ from original paintings."),
    h1="What is a giclée? Reproductions explained",
    intro=("A giclée (pronounced zhee-CLAY) is a high-quality inkjet print, usually on fine art paper or canvas. "
           "The word sounds grand, but it always describes a print, never a hand-made painting."),
    facts=[("Process", "Inkjet printing with pigment or dye inks"),
           ("Name", "From French gicler, to spray or squirt"),
           ("Coined", "Early 1990s, for fine art inkjet prints"),
           ("Tell-tale sign", "Fine random dots under magnification"),
           ("Is it original?", "No, a reproduction unless the artist made it as a digital print")],
    body="""<h2>Where the word came from</h2>
<p>In the late 1980s and early 1990s, printmakers began using large-format inkjet printers, at first adapted Iris proofing printers, to make art reproductions. The term giclée was coined around 1991 to give these prints a distinct name, deliberately avoiding words like "computer" and "inkjet". Today it is used for almost any archival-quality inkjet print with pigment inks, on paper or canvas. There is no technical standard behind the word, so quality varies widely.</p>
<h2>How to recognize a giclée</h2>
<ol class="checks">
<li><b>Dots under magnification.</b> Inkjet prints show a fine, irregular spray of tiny dots, easiest to see in pale areas, skies and gradients. There are no rosettes as in offset printing.</li>
<li><b>Flat surface.</b> Unless texture was added, the surface is perfectly flat; any brushstrokes you see are part of the image, with no shadow in raking light.</li>
<li><b>Edition information.</b> Numbers like 12/250, "AP", "giclée" or a publisher's name on the front, margin or back.</li>
<li><b>Certificate of authenticity.</b> Often supplied with editions; it certifies the print, not a painting.</li>
<li><b>Uniform sheen.</b> Coated canvas prints have exactly the same sheen everywhere, even over "thick" brushwork.</li>
</ol>
<h2>Other kinds of reproduction</h2>
<div class="table-scroll"><table>
<thead><tr><th>Type</th><th>What it is</th><th>How to spot it</th></tr></thead>
<tbody>
<tr><td>Offset lithograph</td><td>Mass-printed poster or book plate</td><td>Rosette dot pattern in four colors</td></tr>
<tr><td>Oleograph</td><td>19th-century color lithograph varnished and embossed to imitate oil</td><td>Paper base, fake canvas texture, dots</td></tr>
<tr><td>Canvas transfer</td><td>Printed image transferred onto canvas</td><td>Dots, canvas texture inside the image, very even surface</td></tr>
<tr><td>Embellished print</td><td>Print with real brushstrokes added</td><td>Texture ignores the image; dots between strokes</td></tr>
<tr><td>Collotype</td><td>Fine photomechanical print, common for art reproductions</td><td>Fine wormlike grain, no regular dots</td></tr>
</tbody></table></div>
<h2>Are giclées worth anything?</h2>
<p>A giclée is a reproduction, and decorative open-edition prints usually have little resale value, whatever was paid for them. Limited editions signed by a well-known living artist can have a market, but it is modest compared with original paintings, and secondary sales are often lower than gallery prices. Some contemporary artists create work digitally and issue giclées as the original artwork; in that case the edition is the work itself. If value matters, ask an independent appraiser, not the seller.</p>
<h2>Giclée vs original print</h2>
<p>Traditional original prints, such as etchings, woodcuts, lithographs and screenprints, are created by the artist on a plate, block, stone or screen specifically to be printed. They are original works of art. A giclée is usually a photographic copy of a painting. The difference matters for value and for how the work should be described.</p>
<h2>Watch for misleading descriptions</h2>
<p>Online listings sometimes describe giclées as "original artwork", "hand-signed museum-quality canvas" or "on canvas, oil effect". Check the small print for "giclée", "print", "reproduction" or "edition". If a "painting" is offered in identical copies or in several sizes, it is a print.</p>
<p>Painting Identifier can tell you which famous painting a reproduction shows, with the artist, date, medium and where the original hangs today. That helps you understand what you own, but the app does not authenticate. For questions of value or originality, consult a qualified appraiser.</p>""",
    faq=[("What does giclée mean?",
          "Giclée comes from the French verb gicler, to spray or squirt. It describes a fine art inkjet print, "
          "usually made with pigment inks on archival paper or canvas."),
         ("Is a giclée an original painting?",
          "No. It is a print. It may be signed and numbered, but it is a reproduction unless the artist created "
          "the image digitally to be issued as an edition."),
         ("How long do giclée prints last?",
          "Pigment inks on archival paper can be very stable in normal indoor light, but fading depends on "
          "the inks, paper, light exposure and framing. Keep them out of direct sun.")],
    related=["original-vs-print", "is-my-painting-valuable", "find-the-artist-signature"],
),
dict(
    key="find-the-artist-signature", kind="k2", lang="en", path="/is-it-original/find-the-artist-signature/",
    title="How to Find and Read the Artist Signature on a Painting",
    desc=("Where to find the signature on a painting, how to read monograms and Latin inscriptions, how to spot "
          "added or printed signatures, and how to research the name."),
    h1="How to find and read an artist's signature",
    intro=("A signature is often the first clue to who painted a picture, but it can be hard to find, hard to read "
           "and sometimes added later. Here is how to look for it, decipher it and judge what it really tells you."),
    facts=[("Where", "Lower corners first, then edges, dark areas and the back"),
           ("Tools", "Raking light, magnifier, phone camera"),
           ("Watch for", "Signatures on top of cracks or varnish"),
           ("Remember", "A signature is evidence, not proof")],
    body="""<h2>Where to look</h2>
<ol class="checks">
<li><b>The lower right and lower left corners.</b> The most common places, often a few centimeters in from the edge.</li>
<li><b>Hidden in the composition.</b> On a rock, a wall, a tree trunk, a piece of paper painted in the picture, or along the base of an object.</li>
<li><b>In dark areas.</b> Signatures in dark brown or black paint disappear in shadows. Raking light shows the slight relief of the letters.</li>
<li><b>Under the frame.</b> The rebate of the frame can cover the edge of the image. A framer can remove it safely.</li>
<li><b>On the back.</b> Some artists signed, titled and dated works on the reverse, on the canvas, stretcher or panel.</li>
</ol>
<p>Photograph each corner in good, even light, then zoom in on the photo and adjust brightness and contrast. A photo taken with the light from the side can reveal letters you cannot see with the naked eye.</p>
<h2>How to read it</h2>
<ul>
<li><b>Monograms.</b> Interlaced initials, such as Albrecht Dürer's famous AD, were common from the 15th century onwards.</li>
<li><b>Latin words.</b> <b>pinxit</b> or <b>pinx.</b> means "painted it", <b>fecit</b> or <b>f.</b> means "made it", and <b>invenit</b> or <b>inv.</b> means "designed it". Rembrandt often signed "Rembrandt f." with a date.</li>
<li><b>Dates.</b> A year may follow the name or appear separately. Read it carefully: 1 and 7, and 5 and 3, are easily confused in old script.</li>
<li><b>Place names.</b> Some artists added the city where they worked, such as "Roma" or "Paris".</li>
<li><b>Dedications.</b> "à mon ami..." or similar dedications to a friend, collector or sitter can help trace provenance.</li>
</ul>
<h2>Is the signature genuine?</h2>
<p>Signatures are the easiest part of a painting to fake, and many honest paintings were "improved" with a famous name later. Things to check:</p>
<ul>
<li><b>Does it sit in or on the paint?</b> An original signature was usually painted while the work was being finished, so it shares the paint's texture and ageing.</li>
<li><b>Does it cross the cracks?</b> If the paint has craquelure but the signature runs smoothly across the cracks, or the paint of the letters has flowed into them, it was added later.</li>
<li><b>Is it on top of the varnish?</b> A signature on top of old, yellowed varnish is suspicious. Under ultraviolet light, conservators can often see whether a signature sits above the varnish layer.</li>
<li><b>Does it match?</b> Compare with signatures on works in museum collections from the same period of the artist's career. Artists changed their signatures over time.</li>
<li><b>Is it printed?</b> On a print, the signature shows the same dots as the rest of the image. A pencil signature in the margin of a print is a different matter: it may be the artist's signature on an edition.</li>
</ul>
<h2>Researching the name</h2>
<p>Search the name with the word "painter" and variant spellings, and look it up in museum collection databases, in artist dictionaries such as Bénézit, and in auction records. Many signatures belong to competent, lesser-known regional painters, which is still a valuable answer. Be wary of famous surnames: there were often several artists in one family, and pupils sometimes signed in a master's style.</p>
<h2>When there is no signature</h2>
<p>Many fine paintings, especially before 1800, were never signed. Read our guide to unsigned paintings for how attributions are made without one.</p>
<p>Painting Identifier can help when the work is a known painting: photograph it and the app tells you the artist, date, medium and where it is now, and you can ask follow-up questions about how the artist usually signed. The app does not verify signatures. For authentication, consult a specialist in the artist, a qualified appraiser or a conservator with UV examination.</p>""",
    faq=[("Where do artists usually sign paintings?",
          "Most often in the lower right corner, then the lower left. Some signed along an object in the "
          "picture, in a dark area, or on the back of the canvas or panel."),
         ("What does 'pinxit' mean on a painting?",
          "Pinxit is Latin for 'painted it' and follows the painter's name. Fecit means 'made it' and invenit "
          "means 'designed it', which is common on prints after another artist's design."),
         ("Does a signature prove my painting is genuine?",
          "No. Signatures can be added or copied. Experts look at the whole painting, its materials, condition "
          "and history, and compare it with documented works."),
         ("How can I read a faded signature?",
          "Photograph it in raking light and under even light, then zoom and increase contrast on your phone. "
          "Ultraviolet examination by a conservator can reveal more.")],
    related=["unsigned-paintings", "craquelure-cracks", "original-vs-print"],
),
dict(
    key="how-old-is-my-painting", kind="k2", lang="en", path="/is-it-original/how-old-is-my-painting/",
    title="How Old Is My Painting? Clues to Date a Painting",
    desc='How to date a painting from its canvas, stretcher, nails, staples, board, labels, pigments and craquelure. Practical dating clues and their limits explained.',
    h1="How old is my painting? Dating clues",
    intro=("A painting's age is written in its materials as much as in its style. The canvas, the stretcher, the "
           "way it is fastened, the labels and even the pigments set limits on when it could have been made."),
    facts=[("Best clues", "Support, stretcher, fastenings, labels, pigments"),
           ("Tools", "Flashlight, magnifier, camera"),
           ("Limit", "Old materials can be reused; style can be copied"),
           ("Confirmation", "Conservator analysis or appraiser")],
    body="""<h2>Think in "not before" and "not after"</h2>
<p>Most physical clues give a date range rather than a year. A material that was invented in a certain year means the painting cannot be earlier than that, but an old material could have been used later. Combine several clues and the range narrows.</p>
<h2>Clues on the back</h2>
<ul>
<li><b>Canvas.</b> Hand-woven linen tends to have irregular threads with slubs; machine-woven canvas is very even. Most modern ready-made canvases are cotton.</li>
<li><b>Stretcher.</b> Simple fixed strainers were common early on. Expandable stretchers with wooden keys or wedges in the corners appeared in the 18th century and became standard in the 19th. Commercial stretchers with machined joints point to the late 19th century or later.</li>
<li><b>Fastenings.</b> Hand-forged tacks have irregular heads; machine-made tacks are uniform. Staples on the back of the stretcher are typical of the mid-20th century onwards.</li>
<li><b>Colormen's stamps.</b> Many 19th-century canvases carry the stamp of the supplier, such as Winsor &amp; Newton (founded 1832) or a Paris art supplier. Suppliers' addresses changed over time, so directories can date a stamp closely.</li>
<li><b>Labels and inscriptions.</b> Exhibition, dealer, framer and auction labels give a date by which the painting existed.</li>
</ul>
<h2>Clues in the support</h2>
<ul>
<li><b>Wooden panel.</b> Typical before the 17th century and for small works later; oak in Northern Europe, poplar in Italy.</li>
<li><b>Copper.</b> Popular for small cabinet paintings in the 16th and 17th centuries.</li>
<li><b>Canvas board and academy board.</b> Card covered with primed canvas or paint ground, used from the 19th century for sketches.</li>
<li><b>Hardboard (Masonite).</b> Invented in the 1920s; a painting on hardboard is not earlier than that.</li>
</ul>
<h2>Clues in the paint</h2>
<p>Some pigments have known introduction dates. Prussian blue was discovered around 1704 to 1706; synthetic ultramarine became available in the late 1820s; cobalt blue and chrome yellow from the early 19th century; viridian from the mid-19th century; titanium white became common only after about 1920; phthalocyanine blue appeared in the 1930s. Acrylic paint means after about 1950. Pigment identification needs a conservator or scientist, but it can expose a copy dressed as an old master instantly. Before the 1840s, paint was sold in bladders rather than metal tubes, and very thick, freely handled outdoor painting became easier only after the tube.</p>
<h2>Clues on the surface</h2>
<p>Natural craquelure takes decades to develop, and yellowed varnish, dirt in the cracks and old retouching all suggest age. But all of these can be faked, and a painting stored in good conditions may show very little. See our guide to craquelure for real and artificial cracks.</p>
<h2>Style and subject</h2>
<p>Clothing, hairstyles, furniture, vehicles and architecture in the picture can date it, because a painter rarely depicts things that did not yet exist. Painting style is a weaker clue on its own, because older styles were constantly imitated.</p>
<h2>Common traps</h2>
<ul>
<li><b>Old frames.</b> Frames are routinely swapped, so an antique frame says little about the picture.</li>
<li><b>Relined canvas.</b> A new lining canvas on the back can hide original evidence.</li>
<li><b>Reused supports.</b> Old panels and canvases were reused, and forgers seek them out.</li>
</ul>
<p>For a known work, Painting Identifier gives you the date along with the artist, medium and period, and you can ask follow-up questions. For your own painting, collect the clues above with photos, and ask a qualified appraiser or paintings conservator to confirm the date.</p>""",
    faq=[("Can you date a painting by its canvas?",
          "Partly. Hand-woven linen, machine-woven canvas and modern cotton suggest broad periods, and supplier "
          "stamps can date a canvas more closely. Old canvases were also reused, so combine clues."),
         ("Do staples mean a painting is modern?",
          "Staples on the back of the stretcher are typical of the mid-20th century onwards. Staples can also be "
          "added during later restoration or restretching, so check whether older tack holes are present too."),
         ("Can cracks tell how old a painting is?",
          "Age cracks take decades to form, so a fine overall network suggests some age. But cracks can be "
          "faked and depend on materials and conditions, so they are never proof on their own.")],
    related=["back-of-the-painting", "craquelure-cracks", "unsigned-paintings"],
),
dict(
    key="back-of-the-painting", kind="k2", lang="en", path="/is-it-original/back-of-the-painting/",
    title="Back of a Painting: Labels, Stamps and Marks Explained",
    desc='What the back of a painting tells you: gallery and exhibition labels, auction marks, canvas stamps, inscriptions and relining. How to read and record them.',
    h1="The back of a painting: labels, stamps and marks",
    intro=("The reverse of a painting is often more informative than the front. Labels, stamps, chalk marks and "
           "inscriptions build up over its life and can reveal its age, its owners and where it has been shown."),
    facts=[("Look for", "Labels, stamps, stencils, inscriptions, chalk marks"),
           ("Tools", "Flashlight, phone camera, soft surface to lay the painting on"),
           ("Rule", "Never remove or clean labels"),
           ("Time", "15 to 30 minutes to photograph and record")],
    body="""<h2>How to examine the back safely</h2>
<p>Lay a clean blanket or foam on a table, take the painting off the wall with both hands, and place it face down only if the paint is stable and not flaking; otherwise ask someone to hold it upright while you look. Do not press on the canvas from behind, as this can crack the paint. Photograph the whole back, then each label and mark separately, with raking light to read faded writing.</p>
<h2>What you might find</h2>
<div class="table-scroll"><table>
<thead><tr><th>Mark</th><th>What it can tell you</th></tr></thead>
<tbody>
<tr><td>Gallery or dealer label</td><td>Who sold it and roughly when; dealers' archives may hold records</td></tr>
<tr><td>Exhibition label</td><td>Where and when it was shown, often with the title and lender</td></tr>
<tr><td>Auction stencils, lot numbers, chalk marks</td><td>Past sales; numbers can sometimes be matched to sale catalogs</td></tr>
<tr><td>Colorman's or canvas stamp</td><td>The art supplier, which helps date the canvas</td></tr>
<tr><td>Framer's label</td><td>Where and approximately when it was framed</td></tr>
<tr><td>Handwritten inscription</td><td>Title, artist, sitter, date, owner or dedication</td></tr>
<tr><td>Inventory or collection numbers</td><td>Former institutional or private collection</td></tr>
<tr><td>Customs and transport stamps</td><td>Movement across borders</td></tr>
</tbody></table></div>
<h2>Relining and other repairs</h2>
<p>If the back shows a second, fresher canvas glued to the original, the painting has been <b>relined</b>. Lining was a routine treatment to strengthen old, weak canvases, especially in the 19th and 20th centuries. It suggests the painting is old enough to have needed it, but it can also hide inscriptions or stamps on the original canvas. Patches, new stretchers, or a canvas that has been cut down are other signs of past treatment, and they matter for both condition and value.</p>
<h2>Panels and boards</h2>
<p>On wooden panels, look for the direction of the grain, cradles (a lattice of wooden battens glued on to stop warping), worm holes, saw marks and seals in wax. On card and hardboard, look for printed manufacturer marks and dates.</p>
<h2>Reading labels with care</h2>
<ul>
<li><b>Labels move.</b> Labels can be transferred from another painting or added to give a false history. Check that the title, size and description match.</li>
<li><b>Labels from the frame.</b> A label on the frame belongs to the frame, which may have been changed.</li>
<li><b>Sensitive history.</b> Marks from the 1930s and 1940s, including some inventory codes and stamps, can relate to wartime confiscation or forced sales. If you find them, consult a provenance researcher; databases such as the German Lost Art Foundation's register and the Art Loss Register exist for this purpose.</li>
</ul>
<h2>What not to do</h2>
<ul>
<li>Do not peel off, wet or tape over labels.</li>
<li>Do not replace old backing boards or stretchers without asking a conservator.</li>
<li>Do not write on the back. Keep notes in a separate file instead.</li>
</ul>
<h2>Turning marks into answers</h2>
<p>Transcribe every label exactly, including partial words, and search the names, galleries and exhibition titles online and in museum archives. Many 19th- and 20th-century exhibition catalogs are digitised. Keep the photos and transcriptions in a single file; this becomes the start of the painting's provenance record and will save an appraiser time.</p>
<p>Painting Identifier can tell you the artist, date and history of a known painting from a photo of the front, and you can ask follow-up questions in the chat, for instance about where the work has been exhibited. For interpreting a label trail and value, consult a qualified appraiser or provenance specialist.</p>""",
    faq=[("Should I remove old labels from the back of a painting?",
          "No. Labels are part of the painting's history and can affect its value. Leave them in place, "
          "photograph them, and ask a conservator if any are coming loose."),
         ("What does a stamp on the back of a canvas mean?",
          "It is usually the mark of the art supplier who sold the canvas or stretcher. Suppliers changed names "
          "and addresses over time, so the stamp can help date the canvas."),
         ("What does it mean if a painting has been relined?",
          "A new canvas was glued to the back of the original to strengthen it. It is a common treatment on "
          "older paintings and usually indicates age and past conservation.")],
    related=["painting-provenance", "how-old-is-my-painting", "find-the-artist-signature"],
),
dict(
    key="craquelure-cracks", kind="k2", lang="en", path="/is-it-original/craquelure-cracks/",
    title="Craquelure: What Cracks in a Painting Tell You",
    desc=("What craquelure is, why oil paintings crack, how age cracks differ from drying cracks and fake "
          "crackle, and when cracking needs a conservator's attention."),
    h1="Craquelure: reading the cracks in a painting",
    intro=("Craquelure is the network of fine cracks that forms in paint and varnish as a painting ages. Its "
           "pattern can hint at age, materials and even where a painting was made, but it can also be faked."),
    facts=[("Cause", "Movement of the support, embrittlement of paint and varnish"),
           ("Time", "Age cracks usually take decades to form"),
           ("Look-alikes", "Drying cracks, crackle varnish, printed cracks"),
           ("Warning sign", "Lifting, cupping or flaking paint")],
    body="""<h2>Why paintings crack</h2>
<p>A painting is a stack of layers: support, ground, paint and varnish. Canvas and wood expand and contract with changes in humidity and temperature, while old oil paint and varnish slowly become hard and brittle. Over the years, the movement of the support breaks the rigid layers into a network of islands. These <b>age cracks</b> usually run through all the layers down to the ground, have sharp edges and form fairly even patterns.</p>
<h2>Types of cracks</h2>
<ul>
<li><b>Age cracks.</b> Fine, sharp, overall networks. On canvas they often form roughly square or rectangular patterns and concentric patterns around points of stress; on panels they often follow the grain of the wood.</li>
<li><b>Drying cracks.</b> Wide cracks with rounded edges that form early, when a fast-drying layer is put over a slow-drying one or when paint contains too much oil or bitumen. Severe drying cracks look like alligator skin and are typical of some 19th-century paintings.</li>
<li><b>Mechanical cracks.</b> Spirals or starbursts from a knock from behind, lines along the inner edge of the stretcher bars, or diagonal cracks from corners pulled too tight.</li>
<li><b>Varnish cracks.</b> Cracks only in the varnish layer, sometimes with a blanched, whitish look.</li>
</ul>
<p>Researchers have shown that craquelure patterns vary with materials and construction, so specialists sometimes find differences between, for example, Italian panels and Flemish panels. This is a supporting clue for experts, not a home test.</p>
<h2>Real or fake?</h2>
<p>Forgers and decorators have long imitated craquelure by baking paintings, rolling canvases over a cylinder, applying two-part crackle varnishes, drawing cracks with a fine pen, or rubbing dark dirt into an artificial network. Clues that cracks may not be genuine:</p>
<ol class="checks">
<li>Cracks only in the top varnish, while the paint beneath is intact.</li>
<li>A pattern that is too regular or identical across very different areas, like a crackle-glaze finish.</li>
<li>Cracks that are drawn or printed: under magnification there is no break in the surface.</li>
<li>Cracks that ignore the support, for example no grain-following cracks on an "old" panel.</li>
<li>A signature or details painted over the cracks, which show that paint was added after the cracks formed.</li>
</ol>
<h2>Printed craquelure</h2>
<p>Many reproductions of old master paintings are printed from photographs of the originals, so the original's craquelure appears in the image. Under magnification these "cracks" are made of printed dots and the surface is flat.</p>
<h2>When cracks are a problem</h2>
<p>Stable craquelure is normal and is usually left alone. Signs that need a conservator's attention include paint that is <b>cupping</b> (the edges of the islands curling up), <b>lifting</b> or <b>flaking</b>, loose flakes in the frame, or fresh losses. Keep the painting flat and stable, do not touch the surface, and do not try to glue or iron it. Stable humidity, ideally around 40 to 60 percent with slow changes, reduces further cracking.</p>
<p>Painting Identifier can identify a known painting and give you its date, medium and history so you know what age of cracking to expect, and you can ask follow-up questions in the chat. To assess cracks on your own painting, and for authenticity or value, consult a paintings conservator or a qualified appraiser.</p>""",
    faq=[("Do cracks mean a painting is old?",
          "Genuine age cracks usually take decades to form, so they suggest some age. But cracks can be faked, "
          "printed or caused by poor materials, so they are only one clue among many."),
         ("Can cracks in a painting be repaired?",
          "Stable cracks are normally left as they are. A conservator can consolidate lifting or flaking paint "
          "and retouch losses, but cracks are not usually filled or hidden."),
         ("What is crackle varnish?",
          "A two-part decorative finish that cracks as it dries, used to give an aged look to furniture, crafts "
          "and reproductions. It produces cracks only in the top layer."),
         ("Should I worry about flaking paint?",
          "Yes. Flaking means paint is detaching. Keep the painting flat, collect any flakes in an envelope, "
          "and contact a paintings conservator promptly.")],
    related=["how-old-is-my-painting", "painting-condition-checklist", "painting-care-and-cleaning"],
),
dict(
    key="is-my-painting-valuable", kind="k2", lang="en", path="/is-it-original/is-my-painting-valuable/",
    title="Is My Painting Valuable? What Decides a Painting's Worth",
    desc='What makes a painting valuable: artist, authenticity, condition, provenance, subject and market. How to research it and when to get a professional appraisal.',
    h1="Is my painting valuable? What really matters",
    intro=("Most paintings found in homes have modest value, a few are worth a great deal, and the difference is "
           "rarely obvious at a glance. Understanding what drives value helps you decide whether a professional "
           "appraisal is worth getting."),
    facts=[("Biggest factor", "Who painted it, and whether that can be proven"),
           ("Also matters", "Condition, provenance, subject, size, medium, rarity"),
           ("Do first", "Rule out a print; photograph and document"),
           ("Who values it", "Independent qualified appraiser or auction specialist")],
    body="""<h2>Step 1: is it a painting at all?</h2>
<p>Reproductions, giclées and decorative canvas prints rarely have significant resale value, however impressive the frame. Start with our original-or-print checklist. If it is hand-painted, carry on.</p>
<h2>What determines value</h2>
<ol class="checks">
<li><b>The artist.</b> By far the biggest factor. A documented artist with an active auction market is worth researching; an unknown amateur's work is usually valued as decoration.</li>
<li><b>Authenticity and attribution.</b> A painting accepted as by the artist is worth many times more than one "attributed to", "circle of" or "after" the same artist. Inclusion in a catalog raisonné, the scholarly list of an artist's works, can be decisive.</li>
<li><b>Condition.</b> Tears, heavy restoration, overpainting, flaking or a badly cleaned surface reduce value.</li>
<li><b>Provenance.</b> A documented history of ownership, exhibitions and publications adds confidence and value. Gaps during 1933 to 1945 need checking.</li>
<li><b>Subject and quality.</b> Within one artist's work, some subjects and periods sell much better than others. A major work is worth more than a quick sketch.</li>
<li><b>Size and medium.</b> Oils usually fetch more than works on paper by the same artist, though there are many exceptions.</li>
<li><b>Market and fashion.</b> Tastes change, and some once-popular schools of painting sell for far less today.</li>
</ol>
<h2>Researching it yourself</h2>
<ul>
<li>Identify the artist if you can: signature, labels, style, and tools such as Painting Identifier, which suggests the artist, date, medium and period from a photo and lets you ask follow-up questions.</li>
<li>Look the artist up in museum collections and artist dictionaries.</li>
<li>Search auction results for comparable works: same artist, medium, size and subject. Several auction houses publish past results, and price databases collect them, often for a fee.</li>
<li>Gather documents: receipts, letters, labels, old photos and family history.</li>
</ul>
<p>Remember that asking prices online are not sale prices, and that a famous name in a listing title does not mean the painting is by that artist.</p>
<h2>Getting a professional opinion</h2>
<p>There are two common routes:</p>
<ul>
<li><b>Auction house specialists</b> often give free verbal estimates of what a work might fetch at auction, hoping to sell it for you.</li>
<li><b>Independent appraisers</b> charge a fee for a written appraisal for insurance, estate, tax, donation or division purposes. Look for membership of a professional body, such as the American Society of Appraisers, the Appraisers Association of America or the International Society of Appraisers in the US, or a RICS-registered valuer in the UK.</li>
</ul>
<p>A reputable appraiser charges a flat or hourly fee, not a percentage of the value, and should not offer to buy the work they appraise. Ask what kind of value they are giving, because insurance replacement value and fair market value can differ widely.</p>
<h2>Signs worth a closer look</h2>
<p>Certain features justify professional advice even before you know the artist: a well-documented provenance, old exhibition or dealer labels, a skilled hand that clearly goes beyond decorative painting, or a signature that matches a recognized artist in museum collections.</p>
<h2>Protect the value while you wait</h2>
<ul>
<li>Do not clean, varnish, reframe or repair the painting.</li>
<li>Do not remove labels or backing.</li>
<li>Store it upright, away from heat, damp and direct sunlight.</li>
</ul>
<p>Painting Identifier identifies and explains paintings; it does not value or authenticate them. Use what you learn to prepare for a conversation with a qualified appraiser.</p>""",
    faq=[("Can an app tell me how much my painting is worth?",
          "No reliable app can value a painting from a photo. Painting Identifier identifies and explains "
          "paintings but does not give valuations. A qualified appraiser examines the work in person."),
         ("How much does a painting appraisal cost?",
          "Fees vary by country, appraiser and the work involved. Reputable appraisers charge a flat or hourly "
          "fee, never a percentage of the painting's value. Auction houses often give free auction estimates."),
         ("Is an old painting automatically valuable?",
          "No. Age alone does not create value. Many old paintings by unknown artists sell for modest sums, "
          "while some recent works are worth far more."),
         ("What does 'attributed to' mean?",
          "It means an expert believes the work is probably by the artist but is not certain. Terms like "
          "'studio of', 'circle of' and 'after' indicate progressively looser connections.")],
    related=["art-appraisal-basics", "painting-provenance", "original-vs-print"],
),
dict(
    key="painting-care-and-cleaning", kind="k2", lang="en", path="/is-it-original/painting-care-and-cleaning/",
    title="How to Care for and Clean a Painting Safely",
    desc='How to care for a painting at home: safe dusting, hanging, light, humidity and storage. Why DIY cleaning is risky and when to call a paintings conservator.',
    h1="How to care for and clean a painting",
    intro=("Most damage to paintings at home is caused by well-meant cleaning, poor hanging and unstable "
           "conditions. A few simple habits protect a painting, and anything beyond light dusting belongs to a "
           "conservator."),
    facts=[("Safe at home", "Light dusting with a soft, dry brush"),
           ("Humidity", "Stable, ideally around 40 to 60 percent"),
           ("Avoid", "Direct sun, radiators, fireplaces, bathrooms, kitchens"),
           ("Tools", "Soft brush, nitrile gloves, padded surface"),
           ("For cleaning", "A qualified paintings conservator")],
    body="""<h2>The safe home routine</h2>
<ol class="checks">
<li><b>Dust gently.</b> Every few months, use a clean, soft, dry brush, such as a wide hake or make-up brush, and sweep lightly across the surface. Skip this entirely if any paint is lifting or flaking.</li>
<li><b>Do not use cloths.</b> Feather dusters and cloths can snag on raised paint and pull flakes away.</li>
<li><b>Handle with clean hands or nitrile gloves.</b> Hold the frame, never the canvas, and carry the painting with both hands, face towards you.</li>
<li><b>Check the hanging.</b> Use two strong hooks, sound wire or D-rings, and check them yearly. Many paintings are damaged when old cord or wire breaks.</li>
</ol>
<h2>Why not clean it yourself?</h2>
<p>The internet is full of home remedies: soapy water, bread, raw potato, saliva, lemon juice, baby wipes, olive oil. They can all cause harm. Water can swell and shrink canvas and lift paint, dissolve gouache and watercolor, and cause a white bloom on varnish. Food residues attract mould and pests. Household cleaners can soften or strip varnish and remove glazes or later retouching, which cannot be put back. Even if a test corner looks fine, damage may appear weeks later.</p>
<p>What looks like dirt is often <b>yellowed varnish</b>. A conservator can remove it selectively with tested solvents and controlled methods, revealing the original colors. This is skilled work that depends on the materials of each painting.</p>
<h2>Light, heat and humidity</h2>
<ul>
<li><b>Light.</b> Direct sunlight fades pigments and paper and heats the surface. Works on paper are especially sensitive.</li>
<li><b>Heat.</b> Avoid hanging above radiators, fireplaces, or near heat vents and spotlights that get hot.</li>
<li><b>Humidity.</b> Rapid changes make canvas and wood move, causing cracks and flaking. Bathrooms, kitchens and damp exterior walls are poor locations. Aim for stable conditions, around 40 to 60 percent relative humidity.</li>
<li><b>Smoke and grease.</b> Tobacco smoke, candles and cooking fumes leave a sticky film on paintings.</li>
</ul>
<h2>Storage</h2>
<ul>
<li>Store paintings upright, on padded blocks, not flat on the floor or stacked face to face.</li>
<li>Separate them with stiff board, and protect the face with acid-free tissue or a dust sheet that does not touch the paint.</li>
<li>Avoid attics, basements and garages, where temperature and humidity swing widely.</li>
<li>Never wrap a painting tightly in plastic for long, which can trap moisture.</li>
</ul>
<h2>Framing and glazing</h2>
<p>Frames protect paintings as well as present them. Make sure the painting sits in the rebate on soft padding and is held with flexible fittings rather than nails driven into the stretcher. A backing board on the stretcher keeps out dust and cushions the canvas against knocks. Works on paper need acid-free mounts and glazing that does not touch the surface.</p>
<h2>When to call a conservator</h2>
<p>Contact a paintings conservator if you see flaking, cupping or loose paint, tears, dents or bulges in the canvas, mould, white haze on the varnish, insect damage, or water or smoke damage. Professional bodies such as the American Institute for Conservation in the US and the Institute of Conservation (Icon) in the UK provide directories of qualified conservators.</p>
<p>Painting Identifier can tell you the medium and date of a known painting from a photo, which helps you understand its needs, and you can ask follow-up questions about the materials. For treatment, condition, authenticity or value, rely on a qualified conservator or appraiser.</p>""",
    faq=[("Can I clean an oil painting with bread or a potato?",
          "No. These traditional tricks leave starchy residues that attract mould and pests, and can abrade the "
          "surface. A soft dry brush is the only safe home method."),
         ("How do I remove yellow varnish from a painting?",
          "Varnish removal is a conservator's job. Solvents strong enough to remove varnish can also remove "
          "paint, glazes and earlier retouching if used without training and testing."),
         ("Where should I not hang a painting?",
          "Avoid direct sunlight, spaces above radiators or fireplaces, bathrooms, kitchens and damp exterior "
          "walls. Stable, moderate conditions are best.")],
    related=["painting-condition-checklist", "craquelure-cracks", "oil-painting"],
),
dict(
    key="how-to-identify-a-painting", kind="k3", lang="en", path="/guides/how-to-identify-a-painting/",
    title="How to Identify a Painting: A Step-by-Step Guide",
    desc='How to identify a painting from a photo or in person: apps, reverse image search, signature, medium, labels and museum databases, step by step.',
    h1="How to identify a painting, step by step",
    intro=("Whether it hangs in a museum, appears in a book or sits in your attic, a painting can usually be "
           "identified by working through a few steps in order. Start with the quickest checks and move to "
           "detailed research only if you need to."),
    facts=[],
    body="""<h2>1. Take a good photo</h2>
<p>Everything starts with a clear image. Photograph the painting straight on, filling the frame, in even daylight, without flash and without reflections. If it is behind glass, angle yourself slightly to avoid glare. Then take close-ups of the signature, any inscriptions and the back. Our guide to photographing paintings has more detail.</p>
<h2>2. Try an identification app</h2>
<p>Painting Identifier is built for this step. Take or upload the photo and the app replies in a chat with the artist, the date, the medium, the place, the period, where the painting is now and its history. For a famous work, such as Munch's <b>The Scream</b>, David's <b>Napoleon Crossing the Alps</b> or Bruegel's <b>The Tower of Babel</b>, that is often the whole answer. You can then ask follow-up questions: what the symbols mean, why the artist painted it, or what else they made. For an unknown painting, the description of style, period and likely medium gives you a starting point.</p>
<h2>3. Run a reverse image search</h2>
<p>Search engines can match your photo to images online. Google Lens, Bing Visual Search and TinEye work differently, so try more than one. Crop the photo to the painted area. A match on a museum website or auction catalog is a strong lead; a match on a poster shop only tells you the composition is well known. See our guide to finding a painting by image.</p>
<h2>4. Read the signature and inscriptions</h2>
<p>Look in the corners and along the edges, use raking light, and photograph what you find. Search the name with "painter" and alternative spellings. Our signature guide explains monograms and Latin inscriptions such as <b>pinxit</b> and <b>fecit</b>.</p>
<h2>5. Identify the medium and support</h2>
<p>Is it oil, acrylic, watercolor, gouache, tempera, pastel or ink? On canvas, panel, paper or board? The medium narrows the date range and the type of artist. Try our medium finder and the technique guides.</p>
<h2>6. Examine the back</h2>
<p>Labels from galleries, exhibitions and auctions, supplier stamps and handwritten notes can name the artist or the title outright. Photograph and transcribe them all.</p>
<h2>7. Check whether it is an original</h2>
<p>If you own the work, rule out a print or reproduction with a magnifier and raking light before spending time on research. Our original-or-print checklist takes a few minutes.</p>
<h2>8. Search museum and auction databases</h2>
<p>Many museums publish their collections online with search by artist, subject and date, and many public-domain images are free to view. Auction houses publish past sale catalogs. If you have a likely artist, a <b>catalog raisonné</b>, the scholarly list of all known works by that artist, may show your painting or a related one.</p>
<h2>9. Ask an expert</h2>
<p>If the trail points to a significant artist, or you need certainty, contact a curator, an auction house specialist or an independent appraiser. Bring your photos, measurements, notes on the back and any documents.</p>
<h2>Common pitfalls</h2>
<ul>
<li><b>Stopping at the first match.</b> A reverse image search that finds the same composition may be showing a famous original, while you own a copy.</li>
<li><b>Trusting a signature alone.</b> Names can be added later or belong to a different artist with the same surname.</li>
<li><b>Cleaning before identifying.</b> Leave the surface alone; evidence and value can be lost.</li>
</ul>
<p>Identification is educational: neither the app nor online tools authenticate a painting or give a value. For those questions, consult a qualified appraiser or conservator.</p>""",
    faq=[("What is the fastest way to identify a painting?",
          "Take a clear, straight-on photo and use an identification app such as Painting Identifier, then "
          "confirm with a reverse image search and the museum's own collection page."),
         ("Can I identify a painting without a signature?",
          "Yes. Style, subject, medium, labels on the back and image searches can all lead to an identification. "
          "Many famous paintings are unsigned."),
         ("Does identifying a painting tell me if mine is the original?",
          "No. Identifying the composition tells you what it shows and who created the original. Whether yours "
          "is the original, a copy or a print needs examination, and for important works an expert.")],
    related=["find-a-painting-by-image", "find-a-painting-by-description", "original-vs-print"],
),
dict(
    key="find-a-painting-by-image", kind="k3", lang="en", path="/guides/find-a-painting-by-image/",
    title="Find a Painting by Image: Reverse Image Search for Art",
    desc='How to find a painting from a photo: reverse image search with Google Lens, Bing and TinEye, a painting identifier app, museum databases and tips.',
    h1="How to find a painting by image",
    intro=("If you have a photo of a painting, you can often find its title, artist and location in minutes. The "
           "trick is to give search tools a clean image and to know how to read what they return."),
    facts=[],
    body="""<h2>Prepare the image</h2>
<ul>
<li><b>Crop to the painting.</b> Remove the frame, wall and surroundings. Search tools match the picture, not the room.</li>
<li><b>Straighten it.</b> Correct the perspective so the painting is a rectangle, not a trapezoid. Most phone photo editors can do this.</li>
<li><b>Fix the light.</b> Avoid glare, flash and strong color casts. Retake the photo in daylight if needed.</li>
<li><b>Try details.</b> If the whole image finds nothing, crop to a distinctive figure, face or building and search again.</li>
</ul>
<h2>Use a painting identifier app</h2>
<p>Painting Identifier is designed for paintings rather than general images. Take or upload a photo, and the app answers in a chat with the artist, date, medium, place, period, current location and history. Because you can ask follow-up questions, you can go beyond the name: ask what the scene depicts, what the symbols mean, or which other versions exist. Munch's <b>The Scream</b>, for example, exists in several painted and pastel versions and a lithograph.</p>
<h2>Use reverse image search</h2>
<div class="table-scroll"><table>
<thead><tr><th>Tool</th><th>Strengths</th></tr></thead>
<tbody>
<tr><td>Google Lens</td><td>Very large index; good with famous works and visually similar images</td></tr>
<tr><td>Bing Visual Search</td><td>Different index; often finds alternative sources and shopping pages</td></tr>
<tr><td>TinEye</td><td>Finds exact and near-exact copies of an image, with dates first seen online</td></tr>
</tbody></table></div>
<p>Try all three, as each can find matches the others miss. Look first for results from museum websites, Wikimedia Commons, auction houses and academic sources, which usually give accurate titles, dates and dimensions.</p>
<h2>Search museum collections directly</h2>
<p>Large museums such as the Metropolitan Museum of Art, the Rijksmuseum, the National Gallery in London and the Art Institute of Chicago have searchable online collections, many with open-access images. If you suspect an artist, browse their works there. Wikidata and Wikimedia Commons also index large numbers of public-domain paintings by artist and subject.</p>
<h2>Reading the results carefully</h2>
<ul>
<li><b>Same image, many sites.</b> Poster and print shops reuse museum images. Follow the trail back to the institution that owns the painting.</li>
<li><b>Similar is not the same.</b> "Visually similar" results may be different paintings in the same style. Compare details: number of figures, position of objects, signature.</li>
<li><b>Versions and copies.</b> Many artists painted several versions, and workshops produced replicas. Check dimensions and medium.</li>
<li><b>Your painting vs the famous one.</b> If a famous museum painting matches yours, yours is almost certainly a copy or reproduction. That is still useful information.</li>
</ul>
<h2>Search more than once</h2>
<p>Results change with every crop. Search the whole picture, then the central figure, then a background detail. If the painting is a portrait, a face crop can find other portraits of the same sitter, which sometimes leads to the artist.</p>
<h2>If nothing matches</h2>
<p>Many paintings, especially by lesser-known or regional artists, have never been photographed online. Move on to the signature, the back of the painting and the medium, and try searching by description using the subject, style and probable period. Online communities of art historians and collectors can also help if you post clear photos of the front, back and signature.</p>
<p>Remember that identification is not authentication. If your search suggests a significant artist, consult a qualified appraiser or the relevant specialist before drawing conclusions about authenticity or value.</p>""",
    faq=[("Can Google identify a painting from a photo?",
          "Google Lens can often match famous paintings and point you to pages about them. It works best with a "
          "cropped, straight, glare-free photo, and less well with unknown paintings."),
         ("What if reverse image search finds nothing?",
          "Try cropping to details, other search engines and a painting identifier app. Then research the "
          "signature, back labels and style, and search museum collections by description."),
         ("Can I find a painting from a screenshot or a book?",
          "Yes. A screenshot or a straight photo of a page in a book works well for identification, as long as "
          "it is sharp and not distorted by glare or the curve of the page.")],
    related=["how-to-identify-a-painting", "find-a-painting-by-description", "photographing-paintings"],
),
dict(
    key="find-a-painting-by-description", kind="k3", lang="en", path="/guides/find-a-painting-by-description/",
    title="Find a Painting by Description When You Have No Photo",
    desc='How to find a painting by describing it: search phrases that work, museum collection searches, subject and style keywords, iconography and who to ask.',
    h1="How to find a painting by description",
    intro=("Remember a painting but have no photo of it? A careful description, the right keywords and a few "
           "specialized databases can lead you to it, often faster than you would expect."),
    facts=[],
    body="""<h2>Write down what you remember</h2>
<p>Before searching, note everything you can recall, even if you are unsure:</p>
<ul>
<li><b>Subject:</b> who or what is shown, how many figures, what they are doing.</li>
<li><b>Setting:</b> landscape, interior, sea, city, night or day, season.</li>
<li><b>Colors and mood:</b> dark and dramatic, pale and misty, bright and flat.</li>
<li><b>Style:</b> realistic, impressionistic with visible brushstrokes, very detailed, flat and decorative.</li>
<li><b>Period clues:</b> clothing, buildings, ships, vehicles.</li>
<li><b>Context:</b> where you saw it (which museum, city, book, film, album cover) and roughly when.</li>
</ul>
<h2>Search phrases that work</h2>
<p>Search engines respond best to the words art historians would use. Combine subject, period and style terms:</p>
<ul>
<li>"painting woman reading letter by window Dutch 17th century"</li>
<li>"painting shipwreck storm Romantic 19th century"</li>
<li>"painting tower many workers biblical Flemish" (which leads to Bruegel's <b>Tower of Babel</b>)</li>
<li>"painting man on rearing horse crossing mountains" (which leads to David's <b>Napoleon Crossing the Alps</b>)</li>
</ul>
<p>Use image search results to scan many candidates quickly. Add or remove one term at a time: "oil painting", "museum", a century, a country or a movement.</p>
<h2>Use iconographic terms</h2>
<p>Many paintings depict well-known stories from the Bible, mythology or history, and these have standard titles. A woman holding a man's head on a platter is <b>Salome</b> or <b>Judith</b>; an angel speaking to a kneeling woman is the <b>Annunciation</b>; a group at a long table is the <b>Last Supper</b>; a skull, an extinguished candle and fruit together form a <b>vanitas</b> still life. Searching the subject title plus a century narrows things dramatically. The Iconclass system, used by many museums, classifies subjects in detail and can help you find the right term.</p>
<h2>Search museum collections</h2>
<p>If you know or suspect the museum where you saw it, search its online collection by keyword, date and department. Large collections such as the Metropolitan Museum of Art, the Rijksmuseum and the National Gallery in London allow keyword searches of titles and descriptions. If you are unsure which museum, use a broader database such as Wikimedia Commons or Wikidata, where paintings are tagged by subject and depicted objects.</p>
<h2>Ask people</h2>
<p>Art history forums and online communities dedicated to identifying artworks are remarkably good at recognizing paintings from descriptions. Post your full description, where and when you saw it and what you have already ruled out. Museum information desks and librarians are also helpful, especially for works in their own collections.</p>
<h2>Once you have a candidate</h2>
<p>Open the museum's page for the painting and compare details. If you find it on display, or in a book or poster, photograph it and use Painting Identifier: the app gives you the artist, date, medium, period, where it is now and its history, and you can ask follow-up questions in the chat. The app works from a photo, so it is the next step once your description search has found an image.</p>
<h2>Common pitfalls</h2>
<ul>
<li><b>Mixing up similar works.</b> Artists often painted the same subject several times, and different artists painted the same stories.</li>
<li><b>Memory drift.</b> Colors, sizes and details shift in memory. Be flexible with your keywords.</li>
<li><b>Film and album art.</b> Many images people remember are details of paintings used on covers or in films; searching the film or album can lead to the painting.</li>
</ul>
<p>If the painting you are trying to find is one you or your family owned, add old photos, letters and receipts to your search. For tracing an owned work's history and value, consult a provenance researcher or a qualified appraiser.</p>""",
    faq=[("How do I find a painting if I only remember what it looks like?",
          "Search using subject, setting, style and period terms together, use image search to scan results, "
          "and search museum collections. Online art identification communities can also help."),
         ("What are good keywords for finding a painting?",
          "Combine what is shown (subject, story), how it looks (style, colors), when it was likely made "
          "(century) and where (country or school), plus 'painting'."),
         ("Can Painting Identifier find a painting from a description?",
          "The app works from a photo. Use a description search to find an image first, then photograph or "
          "upload it to get the artist, date, medium and history, and ask follow-up questions.")],
    related=["find-a-painting-by-image", "how-to-identify-a-painting", "unsigned-paintings"],
),
dict(
    key="unsigned-paintings", kind="k3", lang="en", path="/guides/unsigned-paintings/",
    title="Unsigned Paintings: How to Identify Who Painted It",
    desc=("How to research an unsigned painting: style, materials, back labels, image search and attribution "
          "terms such as attributed to, studio of, circle of and after."),
    h1="Unsigned paintings: how to identify the artist",
    intro=("A missing signature is normal, especially for older works, and it does not mean a painting is "
           "unimportant. Attributions are made by combining many kinds of evidence, which you can start gathering "
           "yourself."),
    facts=[],
    body="""<h2>Why so many paintings are unsigned</h2>
<p>Before the 18th century, signing was far from universal. Many painters worked to commission, and the patron knew who had made the work. Workshops produced paintings collaboratively, under the master's name but with many hands. Altarpieces, portraits and decorative works often carried no signature at all. Even later, artists left sketches, studies and works they considered unfinished unsigned. Signatures can also be hidden under the frame, lost in old restorations or painted on the back.</p>
<h2>Check for a hidden signature first</h2>
<ul>
<li>Look at every corner and along the edges in raking light.</li>
<li>Ask a framer to remove the frame so you can see the covered strip.</li>
<li>Check the back of the canvas, the stretcher bars and panel for inscriptions.</li>
<li>A conservator can examine the surface under UV or infrared light, which sometimes reveals faded or overpainted inscriptions.</li>
</ul>
<h2>Gather other evidence</h2>
<ol class="checks">
<li><b>Labels and history.</b> Gallery, exhibition and auction labels, family records, receipts or old insurance lists often name the artist.</li>
<li><b>Image search.</b> Run a reverse image search and use Painting Identifier, which suggests the artist, date, medium and period from a photo. You can ask follow-up questions such as which painters worked in a similar style.</li>
<li><b>Materials.</b> The support, canvas, stretcher, pigments and medium set a date range and sometimes a region.</li>
<li><b>Subject.</b> Local landscapes, recognisable buildings or sitters can point to a place and a circle of artists.</li>
<li><b>Style and handling.</b> How faces, hands, foliage and skies are painted is the basis of connoisseurship, the expert comparison of a painting with documented works.</li>
</ol>
<h2>How attributions are described</h2>
<p>Auction houses and museums use a standard set of terms to express how certain an attribution is. Although each house defines them in its catalog, the general meanings are:</p>
<div class="table-scroll"><table>
<thead><tr><th>Catalog wording</th><th>General meaning</th></tr></thead>
<tbody>
<tr><td>Full name (e.g. Rembrandt van Rijn)</td><td>In the specialist's opinion, by the artist</td></tr>
<tr><td>Attributed to</td><td>Probably by the artist, but less certain</td></tr>
<tr><td>Studio of / Workshop of</td><td>Made in the artist's studio, possibly under their supervision</td></tr>
<tr><td>Circle of</td><td>By an unknown hand closely associated with the artist, of the period</td></tr>
<tr><td>Follower of / Manner of</td><td>In the artist's style, by a contemporary or later painter</td></tr>
<tr><td>After</td><td>A copy of a known work by the artist, of any date</td></tr>
</tbody></table></div>
<p>The differences matter enormously for value. A painting "after" a master may be worth a small fraction of one "attributed to" the same master.</p>
<h2>Realistic expectations</h2>
<p>Many unsigned paintings can be placed in a period, region or school, such as "Dutch school, 17th century" or "English provincial, about 1840", without ever being given a name. That is a legitimate and useful result. Beware of anyone who quickly assigns a famous name to an unsigned work, especially if they also want to buy or sell it.</p>
<h2>When to involve an expert</h2>
<p>If your evidence points to a known artist, contact a specialist in that artist or period, the committee or scholar responsible for the catalog raisonné if one exists, or a reputable auction house. An independent appraiser can value the painting once the attribution is clear. Painting Identifier provides educational identification and does not authenticate works.</p>""",
    faq=[("Is an unsigned painting worth less?",
          "Not necessarily. Many important old master paintings are unsigned. Value depends on attribution, "
          "quality, condition and provenance, and a signature is only one piece of evidence."),
         ("What does 'circle of' mean on a painting?",
          "It means the work was painted by an unidentified artist working in the same period and closely "
          "associated with the named artist, but not by the artist themselves."),
         ("Can a signature be hidden under the frame?",
          "Yes. The frame rebate covers a strip around the edge, and signatures are sometimes hidden there. A "
          "framer can safely remove the frame so you can check.")],
    related=["find-the-artist-signature", "how-to-identify-a-painting", "painting-provenance"],
),
dict(
    key="painting-condition-checklist", kind="k3", lang="en", path="/guides/painting-condition-checklist/",
    title="Painting Condition Checklist: How to Inspect a Painting",
    desc="A step-by-step checklist to inspect a painting's condition: frame, canvas, paint, varnish, back and past restoration, and when to call a conservator.",
    h1="Painting condition checklist",
    intro=("Whether you are buying, inheriting, insuring or simply looking after a painting, a structured "
           "condition check helps you notice problems early and describe them accurately to an expert."),
    facts=[],
    body="""<h2>Before you start</h2>
<p>Work in good, even light on a clean, padded table. Wash and dry your hands or wear nitrile gloves. Have a flashlight for raking light, a magnifier and your phone ready to photograph everything. Do not touch the painted surface, and if any paint is loose, stop handling the painting and keep it flat.</p>
<h2>The checklist</h2>
<ol class="checks">
<li><b>Frame.</b> Is it secure? Are the corners sound, the hanging fittings strong, and the painting held firmly but not too tightly in the rebate? Loose glass or broken gesso and gilding can damage the picture.</li>
<li><b>Overall plane.</b> Hold your eye level with the surface. Is the canvas flat and taut, or sagging, rippled or bulging? Are there dents or creases, especially along the stretcher bars?</li>
<li><b>Tears and holes.</b> Look for punctures, tears and old patches, both from the front and back.</li>
<li><b>Paint layer.</b> In raking light, look for cracks, cupping, lifting or flaking paint, and losses where the ground or canvas shows through.</li>
<li><b>Varnish.</b> Is it evenly glossy? Yellowed, cloudy, bloomed (white haze), scratched or patchy? Is there dirt, smoke film or fly specks on top?</li>
<li><b>Previous restoration.</b> Look for areas whose color or sheen does not match, smooth fills in a cracked surface, or patches of paint over the cracks. Under ultraviolet light, retouching often appears as dark patches; conservators use this routinely.</li>
<li><b>The back.</b> Check the canvas for stains, mould, insect damage, tears, patches or relining. Check the stretcher keys, labels and inscriptions.</li>
<li><b>Works on paper.</b> Look for foxing (brown spots), discolored mounts, light fading, cockling, tears, tape and mould.</li>
<li><b>Panels.</b> Look for splits along the grain, warping, worm holes, and lifting paint along joints.</li>
</ol>
<h2>What common problems mean</h2>
<div class="table-scroll"><table>
<thead><tr><th>Sign</th><th>Likely meaning</th><th>Urgency</th></tr></thead>
<tbody>
<tr><td>Fine, stable craquelure</td><td>Normal ageing</td><td>Monitor</td></tr>
<tr><td>Cupping, lifting, flaking</td><td>Paint detaching from the ground</td><td>High: call a conservator</td></tr>
<tr><td>White haze on varnish</td><td>Blanching or bloom, often from moisture</td><td>Medium</td></tr>
<tr><td>Yellow-brown overall tone</td><td>Aged varnish and dirt</td><td>Low: cosmetic, treatable</td></tr>
<tr><td>Sagging or rippled canvas</td><td>Loose tension, humidity changes</td><td>Medium</td></tr>
<tr><td>Tear or hole</td><td>Physical damage</td><td>Medium to high</td></tr>
<tr><td>Mould or fuzzy spots</td><td>Damp storage</td><td>High: isolate and seek advice</td></tr>
<tr><td>Brown spots on paper</td><td>Foxing</td><td>Low to medium</td></tr>
</tbody></table></div>
<h2>Record what you find</h2>
<p>Write a short report with the date, the size of the painting, and a description of each issue and its location, such as "upper left, 3 cm tear, patched on reverse". Add overall photos of the front and back, raking-light photos and close-ups. Repeat the check every year or two and after moves, so you can see whether anything is changing. Condition notes like these are exactly what insurers, appraisers and conservators ask for.</p>
<h2>Condition and value</h2>
<p>Condition strongly affects value. Old, honest wear is expected, but extensive overpainting, harsh cleaning, or a canvas cut down from its original size can reduce value considerably. That is why appraisers and auction houses describe condition in detail.</p>
<h2>What not to do</h2>
<ul>
<li>Do not press flakes back down, tape tears or iron canvases.</li>
<li>Do not clean, varnish or retouch.</li>
<li>Do not tighten stretcher keys by hammering them while the painting is in the frame; ask a conservator.</li>
</ul>
<p>Painting Identifier can tell you the medium, date and history of a known work, which helps you understand what to expect from its age, and you can ask follow-up questions. For a professional condition report, treatment or valuation, consult a qualified conservator or appraiser.</p>""",
    faq=[("How do I know if my painting needs restoration?",
          "Lifting or flaking paint, tears, mould, bulging canvas and water damage need a conservator. Yellowed "
          "varnish and dirt are cosmetic and can wait, but a conservator can advise."),
         ("What does blanching on a painting look like?",
          "A whitish, milky haze in the varnish or paint, often after exposure to moisture. It can usually be "
          "treated by a conservator; do not try to rub it away."),
         ("How can I spot previous restoration?",
          "Look for areas with a different color, sheen or texture, smooth patches in a cracked surface, and "
          "paint on top of cracks. UV examination by a conservator reveals much more.")],
    related=["craquelure-cracks", "painting-care-and-cleaning", "photographing-paintings"],
),
dict(
    key="photographing-paintings", kind="k3", lang="en", path="/guides/photographing-paintings/",
    title="How to Photograph a Painting: Lighting, Glare and Details",
    desc='How to photograph a painting with your phone: even lighting, no glare, straight framing, raking-light and detail shots, the back and the signature.',
    h1="How to photograph a painting",
    intro=("A good photo is the foundation of identifying, researching, insuring or selling a painting. With a "
           "phone, daylight and a little care, you can take pictures that are sharp, true in color and useful to "
           "experts."),
    facts=[],
    body="""<h2>Set up the light</h2>
<ul>
<li><b>Soft daylight.</b> Bright indirect daylight near a window, without direct sun on the painting, is the simplest good light.</li>
<li><b>Two lights at 45 degrees.</b> For more control, place two identical lamps on either side, each at about 45 degrees to the painting, to give even light without glare.</li>
<li><b>No flash.</b> Built-in flash creates a hot spot and reflections, especially on varnish and glass.</li>
<li><b>Avoid mixed light.</b> Daylight plus warm bulbs gives uneven color. Turn off room lights if you are using a window.</li>
</ul>
<h2>Frame the shot</h2>
<ol class="checks">
<li><b>Square on.</b> Place the camera at the center of the painting, with the lens parallel to the surface. Tilting causes keystoning, where the rectangle becomes a trapezoid.</li>
<li><b>Step back and zoom slightly.</b> Using 2x zoom from further away reduces wide-angle distortion.</li>
<li><b>Fill the frame.</b> Include the whole painting with a small margin. Take one shot with the frame and one cropped to the image.</li>
<li><b>Keep it sharp.</b> Hold the phone steady with both hands, lean on something, or use a tripod and the timer.</li>
<li><b>Check exposure.</b> Tap to focus on the painting and adjust brightness so whites are not burned out and darks are not black.</li>
</ol>
<h2>Dealing with glass and glare</h2>
<p>Pictures behind glass reflect you, your phone and the room. Darken the room behind you, wear dark clothes, and move slightly off center until the reflection disappears, correcting the perspective afterwards. If it is safe and the work is not fragile, a framer can remove the glass. Never remove glass from a pastel or a fragile work on paper yourself.</p>
<h2>Shots experts want</h2>
<ul>
<li><b>Front, whole painting</b>, with and without the frame.</li>
<li><b>Raking light</b>: one light from the side, almost parallel to the surface, to show texture, brushwork and cracks.</li>
<li><b>Details</b>: faces, hands, the signature, any inscriptions, areas of damage.</li>
<li><b>Back</b>: the whole reverse plus each label, stamp and inscription.</li>
<li><b>Edges</b>: the sides of the canvas or panel, to show paint, tacks or staples.</li>
<li><b>Scale</b>: one photo with a ruler or tape measure, and write down the exact height and width.</li>
</ul>
<p>For color-critical records, add a small grey or color reference card at the edge of the frame in one shot.</p>
<h2>Photos for identification</h2>
<p>For identification apps and reverse image searches, the most important shot is a straight, glare-free, cropped image of the whole picture. In Painting Identifier, take the photo directly or upload one from your gallery; the app replies with the artist, date, medium, place, period, current location and history, and you can ask follow-up questions in the chat. In museums, respect photography rules and never use flash.</p>
<h2>Keep your files organized</h2>
<p>Name the photos clearly, such as "landscape-front.jpg" and "landscape-back-label-1.jpg", and store them with your notes and measurements. A good photo set is useful for insurance, for an appraiser's first look, and as a record if the painting is ever damaged or stolen.</p>
<h2>Common mistakes</h2>
<ul>
<li>Photographing at an angle to avoid reflections and never correcting the distortion.</li>
<li>Using filters or beauty modes that change colors.</li>
<li>Only photographing the front.</li>
</ul>
<p>Photos help an expert decide whether a closer look is worthwhile, but they are no substitute for examination in person when authenticity or value is in question. Consult a qualified appraiser or conservator for those.</p>""",
    faq=[("How do I photograph a painting without glare?",
          "Use soft daylight or two lamps at 45 degrees, turn off the flash, darken the room behind you, and "
          "move slightly off center for glazed works, correcting the perspective afterwards."),
         ("What photos does an appraiser need?",
          "Usually the whole front, the back, the signature, any labels and inscriptions, close-ups of damage, "
          "and exact measurements. Raking-light photos are helpful too."),
         ("Should I take the painting out of the frame to photograph it?",
          "Only if it is safe and easy. Ask a framer for old or fragile works. Never remove glass from pastels or "
          "fragile works on paper yourself.")],
    related=["how-to-identify-a-painting", "find-a-painting-by-image", "painting-condition-checklist"],
),
dict(
    key="art-appraisal-basics", kind="k3", lang="en", path="/guides/art-appraisal-basics/",
    title="Art Appraisal Basics: How to Get a Painting Appraised",
    desc=("How painting appraisals work: types of value, how to find a qualified appraiser, fees, auction "
          "estimates, what to prepare, and red flags to watch out for."),
    h1="Art appraisal basics: getting a painting appraised",
    intro=("An appraisal is a professional opinion of a painting's value for a specific purpose, prepared by "
           "someone qualified to give it. Knowing how appraisals work helps you choose the right expert and get "
           "a useful result."),
    facts=[],
    body="""<h2>Appraisal, estimate or authentication?</h2>
<ul>
<li><b>Appraisal.</b> A formal, usually written, opinion of value for a stated purpose and date, prepared by an appraiser for a fee.</li>
<li><b>Auction estimate.</b> An auction specialist's view of the likely hammer price range if the work is offered at auction. Often free, and given in the hope of consigning the work.</li>
<li><b>Authentication.</b> An expert opinion on whether the work is by a particular artist. This is often a separate question for a recognized specialist in that artist, and an appraiser may rely on it.</li>
</ul>
<h2>Different types of value</h2>
<div class="table-scroll"><table>
<thead><tr><th>Value type</th><th>Typical use</th></tr></thead>
<tbody>
<tr><td>Insurance replacement value</td><td>What it would cost to replace with a comparable work in the retail market; used for insurance</td></tr>
<tr><td>Fair market value</td><td>The price between a willing buyer and seller with reasonable knowledge; used for estates, tax and donations</td></tr>
<tr><td>Marketable cash value</td><td>What you might net from a sale in a reasonable time, after costs</td></tr>
</tbody></table></div>
<p>The same painting can have quite different values depending on purpose. Insurance values are usually higher than what you would receive when selling.</p>
<h2>Finding a qualified appraiser</h2>
<ul>
<li>Look for membership of a recognized professional body with education requirements and an ethics code, such as the American Society of Appraisers, the Appraisers Association of America or the International Society of Appraisers in the US, or a RICS-registered valuer in the UK.</li>
<li>In the US, appraisals for tax purposes are generally expected to follow the Uniform Standards of Professional Appraisal Practice (USPAP).</li>
<li>Choose someone who specializes in paintings, ideally in the relevant period or school.</li>
<li>Ask about experience, qualifications, fees and the form the report will take.</li>
</ul>
<h2>Fees and red flags</h2>
<p>Ethical appraisers charge a flat fee or an hourly rate, never a percentage of the appraised value, which would give them an interest in a high figure. Be cautious if an appraiser:</p>
<ul>
<li>Offers to buy the painting they have just valued.</li>
<li>Gives a high figure quickly without seeing the work or asking about its condition and history.</li>
<li>Charges a percentage of value or a large upfront fee for "authentication certificates".</li>
<li>Pressures you to sell through a particular dealer.</li>
</ul>
<h2>How to prepare</h2>
<ol class="checks">
<li>Measure the painting (image size and frame size).</li>
<li>Photograph the front, back, signature, labels and any damage.</li>
<li>Gather documents: receipts, letters, exhibition catalogs, old photos showing the painting at home, insurance records.</li>
<li>Write down what you know about its history, even family stories.</li>
<li>Note what you have learned about the artist and medium.</li>
<li>Do not clean, repair or reframe the painting first.</li>
</ol>
<h2>What a written appraisal contains</h2>
<p>A proper appraisal report usually includes a description of the work (artist or attribution, title, medium, size, signature), its condition, provenance, the purpose and type of value, the effective date, the method and comparable sales used, the appraiser's qualifications and any limiting conditions. Keep it with your other records, and update insurance appraisals every few years, as markets change.</p>
<h2>Where identification fits in</h2>
<p>Before you pay for an appraisal, it helps to know what you have. Painting Identifier can suggest the artist, date, medium and period from a photo and recognizes famous compositions, which tells you whether a picture is a copy of a well-known work. You can ask follow-up questions in the chat. The app does not value or authenticate paintings; those questions belong to a qualified appraiser.</p>""",
    faq=[("How much does it cost to get a painting appraised?",
          "It depends on the appraiser, country, purpose and complexity. Reputable appraisers charge a flat or "
          "hourly fee rather than a percentage. Auction houses often give free auction estimates."),
         ("Can I get a painting appraised online?",
          "Some appraisers and auction houses give preliminary opinions from photos. For formal appraisals, "
          "especially of significant works, an in-person examination is usually needed."),
         ("Is an auction estimate the same as an appraisal?",
          "No. An auction estimate predicts a likely sale price range at auction. An appraisal is a formal "
          "valuation for a stated purpose, such as insurance or an estate."),
         ("Do appraisers authenticate paintings?",
          "Not usually by themselves. Authentication often depends on recognized specialists in the artist, "
          "scientific analysis and provenance; the appraiser relies on that when valuing.")],
    related=["is-my-painting-valuable", "painting-provenance", "photographing-paintings"],
),
dict(
    key="painting-provenance", kind="k3", lang="en", path="/guides/painting-provenance/",
    title="Painting Provenance: How to Research a Painting's History",
    desc="What provenance is and how to research a painting's ownership history: documents, labels, auction catalogs, archives, the 1933-1945 gap and stolen art.",
    h1="Painting provenance: researching a painting's history",
    intro=("Provenance is the documented history of a painting's ownership, from the artist's studio to today. A "
           "clear provenance supports attribution, adds value and protects you from buying stolen or looted art."),
    facts=[],
    body="""<h2>Why provenance matters</h2>
<ul>
<li><b>Attribution.</b> A chain of ownership leading back to the artist or an early collector supports the attribution.</li>
<li><b>Value.</b> Distinguished former owners, exhibitions and publications add to value and buyer confidence.</li>
<li><b>Legal title.</b> Paintings that were stolen or looted can be claimed by the rightful owners or their heirs, even decades later.</li>
<li><b>Understanding.</b> The story of where a painting has been is part of its interest.</li>
</ul>
<h2>Start with what you have</h2>
<ol class="checks">
<li><b>Family knowledge.</b> Write down who owned it, where it hung and how it was acquired, with approximate dates. Ask older relatives while you can.</li>
<li><b>Documents.</b> Receipts, invoices, letters, wills, inventories, insurance schedules and old photographs showing the painting in a room.</li>
<li><b>The back.</b> Labels from dealers, exhibitions and auction houses, stencilled lot numbers, inventory marks and inscriptions. Photograph and transcribe each one.</li>
</ol>
<h2>Follow the trail</h2>
<ul>
<li><b>Dealers.</b> If a gallery label is present, search the gallery's name; some historic dealers' archives are held by museums and research institutes.</li>
<li><b>Exhibitions.</b> Search the exhibition title and year; many exhibition catalogs are digitised and list lenders.</li>
<li><b>Auctions.</b> Past auction catalogs often list provenance, and auction houses may confirm a sale from their records.</li>
<li><b>Catalog raisonné.</b> For a known artist, the catalog raisonné usually lists each work's provenance, exhibitions and literature.</li>
<li><b>Libraries and archives.</b> Art libraries and photo archives of art historical institutes hold dealer stock books, sale catalogs and photographs of works.</li>
</ul>
<h2>The 1933 to 1945 period</h2>
<p>Large numbers of paintings were confiscated, sold under duress or looted in Europe between 1933 and 1945. A gap in a painting's history during these years, or a sale through certain dealers or auctions of the time, calls for careful checking. Specialized resources exist, including the German Lost Art Foundation's database, the Art Loss Register and national provenance research projects. Museums and auction houses routinely check these periods, and a provenance researcher can help with private works.</p>
<h2>Check stolen art registers</h2>
<p>Before buying, and when researching a work with an incomplete history, check registers of stolen art such as the Art Loss Register and, where relevant, national police databases and the INTERPOL Stolen Works of Art database. A clear search is not a guarantee but is good practice.</p>
<h2>Build a provenance file</h2>
<p>Keep everything in one place: photos of the front and back, transcribed labels, copies of documents, a timeline of owners with dates and sources, and notes on what remains unknown. Be honest about gaps. Appraisers, auction houses and buyers trust a file that distinguishes documented facts from family tradition.</p>
<h2>Common pitfalls</h2>
<ul>
<li><b>Accepting labels at face value.</b> Labels can be moved or faked; check that they match the painting.</li>
<li><b>Confusing versions.</b> A provenance found online may belong to another version or a copy of the same composition.</li>
<li><b>Certificates without substance.</b> A certificate from a seller is not provenance.</li>
</ul>
<p>For a known work, Painting Identifier can give you its history and current location from a photo, and you can ask follow-up questions in the chat; this helps you check whether your painting could be the same work or a copy. For legal questions, authenticity and value, consult a provenance researcher, a qualified appraiser or a lawyer specialized in art.</p>""",
    faq=[("What is provenance in art?",
          "Provenance is the record of a work's ownership history, ideally from the artist to the present, "
          "documented by sales records, labels, letters, exhibitions and publications."),
         ("How do I find out who owned my painting before?",
          "Start with family records and the labels on the back, then follow dealers, exhibitions and auctions "
          "through archives, digitised catalogs and the catalog raisonné if one exists."),
         ("Why is the period 1933 to 1945 important for provenance?",
          "Many artworks were confiscated, looted or sold under duress in Europe then. Gaps in these years need "
          "checking against databases of lost and looted art.")],
    related=["back-of-the-painting", "art-appraisal-basics", "is-my-painting-valuable"],
),
]
