# Content for paintingidentifier.com (content/home_<lang>.py → HOME, content/pages_<lang>.py → PAGES)

App: **Painting Identifier** — iOS (App Store id6736828943, iOS 17.5+) and Android (Google Play com.paintingidentifier).
The app UI is localized (English, Turkish, German, Spanish, French, Portuguese, Italian, Japanese and more) — do NOT say
"app in English".
Facts you may use (store listing + real screenshots only): take or upload a photo of a painting; the app answers in a chat
("New Painting Identifier" screen, question "Who is the artist? What is the painting's history? What style does this
artwork represent?") with details such as Artist, When, Medium, Place, Period, Current Status (where it is now) and the
painting's history; you can ask follow-up questions in the chat ("Enter message…"); works in museums, galleries, books,
at home; AI-powered. Real examples in screenshots: Munch "The Scream", Jacques-Louis David "Napoleon Crossing the Alps",
Bruegel "The Tower of Babel". Premium subscription (do not state prices).
DO NOT claim: ratings, download counts, accuracy %, number of paintings in a database, prices, appraisals/valuations or
authentication by the app, offline use. The app identifies and explains; it does NOT authenticate or value a painting —
say so honestly and recommend a qualified appraiser/conservator for value, authenticity and restoration.
This site is a sister of artworkidentifier.com (museum guides + art movements): do NOT write museum guides or art-movement
pages here. Focus: identifying and understanding a painting you have or see — media/techniques, original vs print,
signatures, dating, condition, value basics.

## home_<lang>.py — HOME dict with EXACTLY these keys
name, locale, badge (en English en_US en-us; de Deutsch de_DE de-de; es Español es_ES es-es; fr Français fr_FR fr-fr;
tr Türkçe tr_TR tr-tr; pt Português pt_BR pt-br; it Italiano it_IT it-it; ja 日本語 ja_JP ja-jp),
hubs {k1, k2, k3, t1, t2} (paths below), title (<=65), desc (140-160),
nav {k1 "Painting techniques", k2 "Is it original?", k3 "Guides", t1 "Original or print?", get "Get the app"},
eyebrow, h1, sub, compat (e.g. "Free on iPhone & Android · iOS 17.5+ · Premium subscription"), qr ("Scan to get the app"),
ex_h2, ex_lead, ex = [(1, "The Scream"), (2, "Napoleon Crossing the Alps"), (4, "The Tower of Babel")] (localize the
painting titles), k1_h2, k1_lead, k2_h2, k2_lead, k3_h2, tools_h2, t1_h2, t1_p, t1_btn, t2_h2, t2_p, t2_btn,
how_h2, steps (3 tuples (title, text)), features_h2, features (6 tuples), shots_alt (3 strings for screenshots 1, 2, 4:
the app answering about The Scream / Napoleon Crossing the Alps / The Tower of Babel),
faq_h2, faq (6-8 tuples; include "Can the app tell me what my painting is worth?" → no, it identifies and explains;
see an appraiser), cta_h2, cta_p, footer_app, footer_k1, footer_more, footer_legal, privacy, terms,
copyright ("Painting Identifier"), sticky ("Identify a painting"), home, related, updated, inline_cta, back,
example ("Real screen from the Painting Identifier app"), facts ("At a glance"), credit ("Photo"),
hub {k1, k2, k3 → (title, desc, h1, intro)},
t1 (original or print checklist) {title, desc, h1, intro, yes ("Yes"), no ("No"), unsure ("Not sure"), btn ("Check"),
  result ("Result"), qs = list of 8 tuples (qkey, question, weight) where weight is +2/+1 for signs of an original and
  -2/-1 for signs of a print, e.g. ("texture", "Can you see raised brushstrokes or paint texture when light hits it from
  the side?", 2), ("dots", "Under a magnifier, do you see a regular pattern of tiny dots?", -2), ("edges", "Does the
  paint continue around the canvas edges?", 1), ("uniform", "Is the surface perfectly flat and evenly glossy everywhere?",
  -1), ("signature", "Is the signature painted (raised, same paint) rather than printed flat?", 1), ("edition", "Is there a
  number like 25/200 or 'giclée' written on it?", -2), ("back", "Does the back show aged canvas/wood, old labels or
  stretcher marks?", 1), ("paper", "Is it on paper with a printed white border?", -1)  — write your own wording,
  levels = [(min_score, title, text) x3] for "likely a print or reproduction", "unclear — look closer", "signs of an
  original painting" (text must say a checklist is not authentication), body (400-500 words), faq (3)},
t2 (medium finder quiz: oil, acrylic, watercolor…) {title, desc, h1, intro, btn ("Find the medium"),
  result ("Most likely"), read ("Read the guide"), retake ("Start again"), qs = list of 5 tuples
  (qkey, question, [(answer, k1_key) x4]) about surface (canvas/board/paper), sheen (glossy/matte/chalky), texture/
  transparency, colour behaviour (glowing layers, flat opaque, soft washes, powdery), age/cracks; every answer maps to one
  of: oil-painting, acrylic-painting, watercolor, gouache, tempera, pastel, fresco, ink-painting (use each at least once),
  body (350-450 words), faq (3)},
disclaimer (identification is educational; for value, authenticity or restoration ask a qualified appraiser or
conservator), not_found (title, text).

## pages_<lang>.py
dict(key="oil-painting", kind="k1", lang="en", path="/painting-techniques/oil-painting/",
     title, desc, h1, intro (2 sentences),
     facts=[("Binder", "Linseed or other drying oil"), ("Surface", "..."), ("Look", "..."), ("Drying", "..."),
            ("Used since", "...")],   # 4-6 rows for k1; 3-5 rows for k2 (e.g. ("Tools", "..."), ("Time", "..."));
                                       # [] for k3
     body="""HTML 500-700 words: <h2>, <h3>, <p>, <ul>/<ol>/<li>, <b>; optional <ol class="checks"> and
             <div class="table-scroll"><table>…</table></div>. Practical, accurate, how to recognize / check, look-alikes,
             famous public-domain examples (pre-1900 artists only), common mistakes. Mention the app 1-2 times naturally
             (photo → artist, date, medium, period, where it is now; ask follow-up questions). For value/authenticity
             always point to qualified experts.""",
     faq=[3-4 tuples], related=[3 valid keys])

Keys (all 26, this order):
k1 painting techniques: oil-painting, acrylic-painting, watercolor, gouache, tempera, fresco, pastel, ink-painting,
   oil-vs-acrylic, watercolor-vs-gouache
k2 is it original? (identify your own painting): original-vs-print, giclee-and-reproductions, find-the-artist-signature,
   how-old-is-my-painting, back-of-the-painting, craquelure-cracks, is-my-painting-valuable, painting-care-and-cleaning
k3 guides: how-to-identify-a-painting, find-a-painting-by-image, find-a-painting-by-description, unsigned-paintings,
   painting-condition-checklist, photographing-paintings, art-appraisal-basics, painting-provenance

Paths: EN hubs /painting-techniques/ /is-it-original/ /guides/ tools /original-or-print/ /medium-finder/
 DE /de/maltechniken/ /de/original-oder-druck-erkennen/ /de/ratgeber/ /de/original-oder-druck/ /de/maltechnik-bestimmen/
 ES /es/tecnicas-de-pintura/ /es/es-original/ /es/guias/ /es/original-o-copia/ /es/identificar-tecnica/
 FR /fr/techniques-de-peinture/ /fr/est-ce-un-original/ /fr/guides/ /fr/original-ou-reproduction/ /fr/identifier-la-technique/
 TR /tr/resim-teknikleri/ /tr/orijinal-mi/ /tr/rehber/ /tr/orijinal-mi-baski-mi/ /tr/teknik-bulucu/
 PT /pt/tecnicas-de-pintura/ /pt/e-original/ /pt/guias/ /pt/original-ou-copia/ /pt/identificar-tecnica/
 IT /it/tecniche-pittoriche/ /it/e-originale/ /it/guide/ /it/originale-o-stampa/ /it/riconoscere-la-tecnica/
 JA /ja/techniques/ /ja/original/ /ja/guides/ /ja/original-or-print/ /ja/medium-finder/
 pages: <hub><localized-ascii-slug>/
Lengths: title <= 65 (ja <= 35), desc 140-160 (ja 60-110).
Verify: python3 -c "import sys;sys.path.insert(0,'/Users/asilarslan/paintingidentifier');from content.home_XX import HOME;from content.pages_XX import PAGES;print(len(PAGES))"
