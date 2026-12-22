# English home page, UI strings and the two tools (original-or-print checklist, medium finder).
# Only facts from the store listing and real app screenshots. No ratings, prices, user counts or accuracy claims.

HOME = dict(
    name="English",
    locale="en_US",
    badge="en-us",
    hubs=dict(k1="/painting-techniques/", k2="/is-it-original/", k3="/guides/",
              t1="/original-or-print/", t2="/medium-finder/"),
    title="Painting Identifier: Identify a Painting From a Photo",
    desc=("Photograph a painting to learn its artist, date, medium, period and where it is now. Free "
          "guides: original or print, signatures, age and painting techniques."),
    nav=dict(k1="Painting techniques", k2="Is it original?", k3="Guides", t1="Original or print?", get="Get the app"),
    eyebrow="AI painting identifier for iPhone and Android",
    h1="Identify any painting from a photo",
    sub=("Point your camera at a painting in a museum, a gallery, a book or on your own wall. Painting Identifier "
         "tells you who painted it, when, in what medium and period, where it is today and the story behind it, "
         "then lets you ask follow-up questions in a chat."),
    compat="Free on iPhone & Android · iOS 17.5+ · Premium subscription",
    qr="Scan to get the app",
    ex_h2="Real answers from the app",
    ex_lead=("These are real screens from Painting Identifier: one photo, and the app replies with the artist, date, "
             "medium, place, period, current location and history of the work."),
    ex=[(1, "The Scream"), (2, "Napoleon Crossing the Alps"), (4, "The Tower of Babel")],
    k1_h2="How to recognize painting techniques",
    k1_lead=("Oil, acrylic, watercolor, gouache, tempera, fresco, pastel and ink each leave visible clues. "
             "Learn what to look for on the surface, the edges and the back."),
    k2_h2="Is your painting an original?",
    k2_lead=("Original or print, how old it is, whose signature it carries and what the labels on the back mean: "
             "practical checks you can do at home before you call an expert."),
    k3_h2="Guides to identifying and researching a painting",
    tools_h2="Free tools",
    t1_h2="Original or print? Take the 8-question check",
    t1_p=("Answer eight quick questions about texture, edges, dots, numbering and the back of the work, and see "
          "whether the clues point to a hand-painted original or a reproduction."),
    t1_btn="Start the check",
    t2_h2="Which medium is it? Try the medium finder",
    t2_p=("Five questions about the surface, sheen, texture, color and cracks suggest whether you are looking at "
          "oil, acrylic, watercolor, gouache, tempera, fresco, pastel or ink."),
    t2_btn="Find the medium",
    how_h2="How it works",
    steps=[
        ("Take or upload a photo", "Photograph the painting straight on, or pick an image from your gallery. "
         "It works with paintings in museums, galleries, books and at home."),
        ("Read the answer", "The app replies in a chat with the artist, date, medium, place, period, where the "
         "painting is now and its history."),
        ("Ask follow-up questions", "Want to know about the style, the symbolism or the artist's life? Type your "
         "question and keep the conversation going."),
    ],
    features_h2="What you get",
    features=[
        ("Artist and date", "Who painted it and when, with the period and art movement it belongs to."),
        ("Medium and place", "Oil on canvas, tempera on panel or fresco, and where the work was made."),
        ("Where it is now", "The current status of the painting, such as the museum or collection that holds it."),
        ("The story behind it", "The painting's history, commission and meaning, explained in plain language."),
        ("Chat follow-ups", "Ask about the style, details, symbols or the artist's other works in the same chat."),
        ("In your language", "The app is localised into English, Turkish, German, Spanish, French, Portuguese, "
         "Italian, Japanese and more."),
    ],
    shots_alt=[
        "Painting Identifier answering about The Scream by Edvard Munch: artist, date, medium, place and history",
        "Painting Identifier answering about Napoleon Crossing the Alps by Jacques-Louis David",
        "Painting Identifier answering about The Tower of Babel by Pieter Bruegel the Elder",
    ],
    faq_h2="Frequently asked questions",
    faq=[
        ("How do I identify a painting from a photo?",
         "Open Painting Identifier, take a photo of the painting or upload one from your gallery, and the app "
         "replies with the artist, date, medium, period, where it is now and its history. Shoot straight on, in "
         "even light, with the whole picture in the frame."),
        ("Does it work with paintings at home, not just famous ones?",
         "Yes, you can photograph any painting, including one on your own wall or in a book. Well-known works are "
         "easiest to name; for an unknown or unsigned picture the app describes the likely style, period and "
         "medium, which gives you a starting point for further research."),
        ("Can the app tell me what my painting is worth?",
         "No. Painting Identifier identifies and explains paintings; it does not value or authenticate them. For a "
         "valuation, ask a qualified, independent appraiser or a reputable auction house."),
        ("Can it tell if my painting is an original or a print?",
         "The app does not authenticate artworks. Our free original-or-print checklist and guides show you what to "
         "look for, such as dot patterns, brushstroke texture and edition numbers, but only an expert examination "
         "can confirm an original."),
        ("Can I ask questions about the painting?",
         "Yes. After the first answer you can type follow-up questions in the chat, for example about the "
         "symbolism, the technique or other works by the same artist."),
        ("Which languages does the app support?",
         "The app interface is available in English, Turkish, German, Spanish, French, Portuguese, Italian, "
         "Japanese and more."),
        ("Is Painting Identifier free?",
         "The app is free to download on iPhone and Android. Some features need a Premium subscription; see the "
         "App Store or Google Play listing for current options."),
    ],
    cta_h2="Know what you are looking at",
    cta_p="Photograph a painting and get its artist, date, medium and story in seconds, then ask anything you like.",
    footer_app="The app",
    footer_k1="Techniques",
    footer_more="More",
    footer_legal="Legal",
    privacy="Privacy Policy",
    terms="Terms of Use",
    copyright="Painting Identifier",
    sticky="Identify a painting",
    home="Home",
    related="Related guides",
    updated="Updated",
    inline_cta="Have a painting in front of you? Photograph it with Painting Identifier and ask follow-up questions.",
    back="Back",
    example="Real screen from the Painting Identifier app",
    facts="At a glance",
    credit="Photo",
    hub=dict(
        k1=("Painting Techniques: How to Identify the Medium",
            "How to tell oil, acrylic, watercolor, gouache, tempera, fresco, pastel and ink apart by surface, sheen, "
            "texture, cracks and support, with famous examples.",
            "Painting techniques and how to recognize them",
            "Every medium leaves fingerprints: the way light sits on the surface, how the paint builds up, how it "
            "cracks and what it was painted on. These guides show you what to look for, which media are easily "
            "confused, and how to check without damaging anything."),
        k2=("Is My Painting an Original? Checks You Can Do at Home",
            "Original or print, giclee or hand-painted, how old it is, whose signature it is and what the back "
            "tells you: practical checks before you consult an expert.",
            "Is it original? Identify the painting you own",
            "Found a painting in an attic, inherited one or bought one at a flea market? Start here. These guides "
            "walk you through the physical evidence on the front, the edges and the back, explain what it can and "
            "cannot prove, and tell you when to call a professional."),
        k3=("Guides: Identify, Research and Document a Painting",
            "Step-by-step guides to identifying a painting by image or description, unsigned works, condition, "
            "photography, appraisal and provenance research.",
            "Guides to identifying and researching paintings",
            "From a quick reverse image search to a full provenance file, these guides cover the research side: "
            "how to find a painting, how to document it properly, and how to work with appraisers and conservators."),
    ),
    t1=dict(
        title="Original or Print? Free 8-Question Painting Checklist",
        desc=("Is your painting hand-painted or a reproduction? Answer 8 questions about texture, dots, edges, "
              "numbering and the back to see which way the evidence points."),
        h1="Original or print? An 8-question checklist",
        intro=("Look at the painting in good light, with a magnifier or your phone's zoom if you have one, and "
               "answer each question honestly. Choose \"Not sure\" when you cannot tell; it does not count either way."),
        yes="Yes",
        no="No",
        unsure="Not sure",
        btn="Check",
        result="Result",
        qs=[
            ("texture", "When you light the surface from the side, can you see raised brushstrokes, ridges or "
             "lumps of paint?", 2),
            ("dots", "Under a magnifier, do you see a regular pattern of tiny colored dots (like a magazine "
             "photo) instead of continuous strokes?", -2),
            ("edges", "Does the paint carry on around the edges of the canvas, with uneven brushwork where it "
             "wraps over the stretcher?", 1),
            ("uniform", "Is the whole surface perfectly flat, with exactly the same gloss everywhere, even where "
             "the picture shows thick brushwork?", -1),
            ("signature", "Is the signature written in paint that sits on top of the surface, rather than "
             "printed flat into the image?", 1),
            ("edition", "Is there a number such as 25/200, the word 'giclée', 'print' or a publisher's "
             "stamp on the front, margin or back?", -2),
            ("back", "Does the back show aged canvas or wood, old labels, handwritten inscriptions or wear from "
             "a stretcher or frame?", 1),
            ("paper", "Is the image on paper or thin board with a clean, unpainted white border printed around "
             "it?", -1),
        ],
        levels=[
            (-11, "Likely a print or reproduction",
             "Several clues point to a printed image: dot patterns, edition numbers, a flat uniform surface or a "
             "printed border. It may still have been hand-embellished with brushstrokes, and an original print "
             "(etching, lithograph, screenprint) can have value of its own. A checklist is not authentication; "
             "if the work matters to you, show it to a qualified appraiser."),
            (-1, "Unclear: look closer",
             "The evidence is mixed or you were unsure on several points. Check the surface under a magnifier and "
             "in raking light, examine the back, and read our guide to telling an original from a print. A "
             "checklist is not authentication; an appraiser or conservator can examine it properly."),
            (3, "Signs of an original painting",
             "The answers point to paint applied by hand: real texture, painted edges, a painted signature and an "
             "aged back. That suggests a hand-made painting, but not who made it, when, or what it is worth. A "
             "checklist is not authentication; for attribution and value consult a qualified appraiser."),
        ],
        body="""<h2>How the checklist works</h2>
<p>Each answer adds or subtracts points. Signs of hand-applied paint, such as raised brushstrokes, paint wrapping around the canvas edges, a signature that sits on top of the surface and an aged back, push the score up. Signs of a printing process, such as a regular dot pattern, an edition number, a perfectly uniform surface or a printed white border, push it down. Answering "Not sure" scores nothing, so the result only reflects what you could actually see.</p>
<h2>How to look at the surface</h2>
<p>Take the painting off the wall if you can do so safely and put it near a window or under a single lamp. Hold a flashlight or your phone light almost flat against the surface. This <b>raking light</b> throws shadows behind every ridge of paint. A hand-painted oil or acrylic usually shows irregular texture that follows the forms in the picture. A print is flat, or shows texture that does not match the image, such as the canvas weave printed into the picture or a clear gel brushed over it in random swirls.</p>
<p>Then use a magnifier, a jeweller's loupe or your phone's macro mode. Offset lithographs and magazine-style prints are made of tiny dots arranged in rosettes. Inkjet and giclée prints show a fine, random spray of dots, most visible in pale areas and skies. Paint, by contrast, shows continuous strokes, mixed colors within a single stroke, and occasionally bristle hairs or dust trapped in the layer.</p>
<h2>Why the back matters</h2>
<p>The back of a painting is often harder to fake than the front. Old canvas darkens and becomes brittle, wooden stretchers shrink and pick up marks, and labels from framers, dealers and exhibitions accumulate over the years. A bright white, machine-woven canvas on a brand-new stretcher stapled at the back does not rule out an original, but it does make an old painting unlikely. Our guide to the back of a painting explains what common labels and stamps mean.</p>
<h2>Tricky cases</h2>
<ul>
<li><b>Hand-embellished prints:</b> a printed canvas with brushstrokes added on top. Look for texture that ignores the image underneath and dots visible in the flat areas.</li>
<li><b>Oleographs:</b> 19th-century color lithographs varnished and embossed to imitate oil paintings. The canvas texture is pressed into paper, and dots show under magnification.</li>
<li><b>Original prints:</b> etchings, woodcuts, lithographs and screenprints made by or with the artist are originals in their own right, even though they are numbered.</li>
<li><b>Copies:</b> a hand-painted copy of a famous picture passes the texture test but is still not the original.</li>
</ul>
<p>Use the result as a guide to where to look next, not as a verdict. If the painting might be important, a qualified appraiser or paintings conservator can confirm what it is.</p>""",
        faq=[
            ("Can a print have brushstroke texture?",
             "Yes. Many canvas reproductions are brushed with clear gel or acrylic to imitate impasto, and some "
             "are hand-embellished with real paint. Check whether the texture follows the image and look for dots "
             "in the smooth areas."),
            ("Is a numbered print worthless?",
             "Not necessarily. An original print made by the artist, or a limited edition signed by a sought-after "
             "artist, can be valuable. Mass-produced decorative reproductions usually have little resale value."),
            ("Does a high score prove my painting is genuine?",
             "No. It suggests the paint was applied by hand, but not who painted it or when. Attribution and "
             "authenticity need examination by an expert."),
        ],
    ),
    t2=dict(
        title="Medium Finder: Is It Oil, Acrylic, Watercolor or Gouache?",
        desc=("Not sure what your painting is made with? Answer 5 questions about surface, sheen, texture, color "
              "and cracks to find the most likely painting medium."),
        h1="Medium finder: what is this painting made with?",
        intro=("Look at the painting in daylight and from a low angle, then pick the answer that fits best. Each "
               "answer points to a medium, and the one with the most points is your most likely match."),
        btn="Find the medium",
        result="Most likely",
        read="Read the guide",
        retake="Start again",
        qs=[
            ("surface", "What is it painted on?", [
                ("Canvas stretched over a wooden frame", "oil-painting"),
                ("A rigid wooden panel with a smooth white ground, sometimes with gold leaf", "tempera"),
                ("Paper, often slightly textured, perhaps rippled", "watercolor"),
                ("A plaster wall or a piece of plaster removed from a wall", "fresco"),
            ]),
            ("sheen", "How does the surface catch the light?", [
                ("Deep, rich gloss or satin, like varnished wood", "oil-painting"),
                ("An even, slightly plastic satin sheen", "acrylic-painting"),
                ("Completely matte and velvety, like a poster", "gouache"),
                ("Dusty and powdery, with no shine at all", "pastel"),
            ]),
            ("texture", "What does the paint itself look like close up?", [
                ("Thick, buttery strokes with soft peaks that hold the brush marks", "oil-painting"),
                ("Thick strokes with crisp, rubbery edges, as if set very fast", "acrylic-painting"),
                ("Thin and transparent: the paper shows through the color", "watercolor"),
                ("Black or grey lines and washes, from crisp brushwork to soft mist", "ink-painting"),
            ]),
            ("color", "How do the colors behave?", [
                ("Glowing depth, as if light passes through several layers", "oil-painting"),
                ("Flat, opaque areas, with light colors painted cleanly over dark", "gouache"),
                ("Soft washes, blooms and edges where wet color spread", "watercolor"),
                ("Strokes of pure color that look like chalk and could smudge", "pastel"),
            ]),
            ("age", "Are there cracks or signs of age?", [
                ("A fine net of cracks across the whole surface", "oil-painting"),
                ("Tiny hatched strokes and fine cracks on an old wooden panel", "tempera"),
                ("No cracks at all, bright fresh colors, looks fairly modern", "acrylic-painting"),
                ("Patches of lost plaster, stains or seams where wall sections join", "fresco"),
            ]),
        ],
        body="""<h2>How the medium finder works</h2>
<p>Every painting medium is simply pigment held together by a binder, and the binder decides how the paint looks and ages. Drying oil gives depth and gloss; acrylic polymer dries fast into a flexible plastic film; gum arabic keeps watercolor transparent and gouache matte; egg yolk makes tempera dry quickly in fine strokes; lime plaster locks fresco pigments into the wall; pastel has almost no binder at all; and ink painting relies on soot or pigment in water and glue. Your answers point to the medium whose typical behavior best matches what you see.</p>
<h2>Tips for better answers</h2>
<ul>
<li><b>Use raking light.</b> Light from a low side angle shows impasto, brush marks and cracks that you cannot see head-on.</li>
<li><b>Look at the edges.</b> The sides of a canvas or the margins of a sheet often show the paint more honestly than the center, without varnish or framing.</li>
<li><b>Ignore the glass.</b> Works on paper are usually framed behind glass, which makes them look glossier than they are. Judge sheen only on the unglazed surface.</li>
<li><b>Do not test with water or solvents.</b> Rubbing a corner with a damp cloth can dissolve gouache, smudge pastel or lift a varnish. Leave solvent tests to a conservator.</li>
</ul>
<h2>Common mix-ups</h2>
<p>Oil and acrylic are the pair most often confused, especially in modern works. Acrylic paint has been sold to artists since the 1950s, so a painting securely dated earlier than that will not be acrylic. Watercolor and gouache are both water-based and often used together on the same sheet; transparency is the key difference. Old varnished tempera panels can look like oil, and many paintings from the 15th and 16th centuries combine both. Mixed media is common, so treat the result as the most likely main medium rather than the only one.</p>
<p>If you have a photo of the work, Painting Identifier can also suggest the medium along with the artist, date and period, and you can ask a follow-up question about how it was painted. Either way, use the result as a starting point: a paintings conservator can confirm the medium with magnification, UV light and, if needed, scientific analysis.</p>""",
        faq=[
            ("Can a painting use more than one medium?",
             "Yes. Watercolor with gouache highlights, tempera underpainting with oil glazes, and pastel over "
             "gouache are all common. The quiz names the medium that best matches the overall look."),
            ("How can I tell oil from acrylic without damaging the painting?",
             "Look at sheen, texture and edges, check the date and the back of the canvas, and compare with our "
             "oil vs acrylic guide. Avoid solvent tests; a conservator can do them safely if needed."),
            ("Why does the medium matter?",
             "It helps date the work, guides how it should be cleaned, framed and stored, and is one of the first "
             "things an appraiser or conservator will want to know."),
        ],
    ),
    disclaimer=("Identification on this site and in the app is educational. For the value, authenticity or "
                "restoration of a painting, ask a qualified appraiser or conservator."),
    not_found=("Page not found",
               "The page you were looking for does not exist or has moved. Try the painting techniques, the "
               "original-or-print check or our guides."),
)
