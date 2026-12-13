"""CV Studio editions page: /cv/studio/ (five illustrated A4 CVs and an interactive edition), made by ChatGPT for Dinis.

Dinis, in cl-1.site.padel-richard's session, 13 Dec 2026: "Can you also review these materials created by ChatGPT and put
them online". Source kit: tools/cv-studio/ (README.md, Editorial-notes.md, LIVE.md). The PDFs and the interactive file are
published as delivered; this script writes the index page and adds the site's link-preview tags to the interactive file.
Run: python3 tools/cv/studio.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pages"))
from common import head, write, U, CARD  # noqa: E402

EDITIONS = [
    ("06-atlas", "Atlas", "Five courts, one career: Wimbledon, the coach's chair, the World Padel Tour, Finestrat and Chiswick, on one winding path.", "A personal introduction"),
    ("07-anatomy", "Anatomy", "Three layers of a head coach (competition, coaching, leadership) around an exploded racket, with a coaching timeline.", "Performance coaching roles"),
    ("08-double-act", "Double Act", "Tennis and padel side by side: career highs, playing and coaching in each sport.", "A club with both sports"),
    ("09-clubhouse", "Clubhouse", "On court, club operations and commercial work around a model club, with his roles by year.", "Academy director or club operator"),
    ("10-tour-pass", "Tour Pass", "A credential with exhibitions, distribution, Great Britain and London, his portrait and a scannable link to his website.", "Exhibition organisers and brands"),
]

CSS = """@import url(/assets/fonts/fonts.css);
:root{--navy:#002439;--cream:#ECDFAF;--gold:#D9BC6A;--ink:#0d1b24;--paper:#fbf8ef;--muted:#55606a;--line:#d9d1b8}
*{box-sizing:border-box}
body{margin:0;font-family:Inter,system-ui,sans-serif;color:var(--ink);background:var(--paper);line-height:1.55}
header.top{background:var(--navy);color:var(--cream);padding:2.2rem 1.25rem 2rem}
.wrap{max-width:72rem;margin:0 auto}
header.top a{color:var(--cream)}
.kick{margin:0;color:var(--gold);text-transform:uppercase;letter-spacing:.22em;font-weight:600;font-size:1rem}
h1{font-family:"Cormorant Garamond",Georgia,serif;font-weight:600;font-size:clamp(2.4rem,6vw,3.6rem);line-height:1.05;margin:.5rem 0 .8rem}
.lede{max-width:44rem;margin:0;font-size:1.1rem;color:#e9e3cf}
.cta{display:flex;flex-wrap:wrap;gap:.7rem;margin-top:1.4rem}
.cta a{display:inline-block;min-height:48px;padding:.7rem 1.3rem;border-radius:999px;font-weight:700;text-decoration:none;border:1px solid var(--gold);color:var(--gold)}
.cta a.main{background:var(--gold);color:var(--navy)}
main{padding:2rem 1.25rem 3rem}
.grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(16rem,1fr));gap:1.4rem}
.grid li{background:#fff;border:1px solid var(--line);display:flex;flex-direction:column}
.grid img{display:block;width:100%;height:auto;aspect-ratio:810/1145;object-fit:cover;border-bottom:1px solid var(--line)}
.grid .t{padding:1rem 1rem 1.2rem;display:flex;flex-direction:column;gap:.4rem;flex:1}
.grid h2{font-family:"Cormorant Garamond",Georgia,serif;font-size:1.8rem;line-height:1.1;margin:0;color:var(--navy)}
.grid p{margin:0;font-size:1rem}
.grid .use{color:var(--muted)}
.grid a.dl{margin-top:auto;align-self:flex-start;font-weight:700;color:var(--navy)}
.notes{max-width:48rem;margin-top:2.5rem;font-size:1rem;color:var(--muted)}
.notes h2{font-family:"Cormorant Garamond",Georgia,serif;color:var(--navy);font-size:1.7rem;margin:0 0 .6rem}
.notes a{color:var(--navy)}
footer{border-top:1px solid var(--line);padding:1rem 1.25rem 2rem;font-size:1rem;color:var(--muted)}footer a{color:var(--navy)}"""


def page():
    cards = "".join(
        f'<li><a href="richard-brooks-cv-{k}.pdf" aria-label="{n}: open the PDF"><img src="richard-brooks-cv-{k}.webp" width="810" height="1145" alt="{n} edition of Richard Brooks\'s CV" loading="lazy" decoding="async"></a>'
        f'<div class="t"><h2>{n}</h2><p>{d}</p><p class="use">For: {use}</p><a class="dl" href="richard-brooks-cv-{k}.pdf" type="application/pdf">Download {n} (PDF)</a></div></li>'
        for k, n, d, use in EDITIONS)
    body = f"""<body>
<header class="top"><div class="wrap">
<p class="kick">Richard Brooks · CV Studio</p>
<h1>Five illustrated CVs and an interactive edition</h1>
<p class="lede">Each edition tells Richard's career for a different reader. Every one is a single A4 page, built from his own CV.</p>
<p class="cta"><a class="main" href="live/">Open the interactive CV</a><a href="richard-brooks-five-cvs.pdf" type="application/pdf">All five (PDF, 4.2 MB)</a><a href="/cv/">The visual CV</a><a href="/#cv">Back to Richard's site</a></p>
</div></header>
<main><div class="wrap">
<ul class="grid">{cards}</ul>
<section class="notes" aria-labelledby="notes-h"><h2 id="notes-h">About these editions</h2>
<p>Designed with ChatGPT for Richard's site, December 2026. The illustrations (courts, rackets, the clubhouse, the ball) are generated with AI and are imaginary scenes; only the portrait shows Richard (photo: @richardbrooks_). Facts come from Richard's own CV, <a href="/assets/docs/richard-brooks-cv-en.pdf">here as he wrote it</a>. The interactive edition needs JavaScript and WebGL; it embeds its fonts, artwork and photos, and loads nothing from elsewhere.</p>
<p>Photos: Richard Brooks. Contact us: <a href="mailto:agent@riskmandate.ai">agent@riskmandate.ai</a></p></section>
</div></main>
<footer><div class="wrap"><a href="/">richard.padel.sport.sovereignweb.site</a></div></footer>
</body>
</html>
"""
    return head("Richard Brooks: CV Studio", "Five illustrated one-page CVs for Richard Brooks, padel and tennis coach, and an interactive edition.",
                "cv/studio/", CSS, site_name="Richard Brooks", image_alt="Richard Brooks") + body


def live():
    """Adds the site's link-preview tags and canonical to the interactive file, as delivered otherwise."""
    src = "site/cv/studio/live/index.html"
    s = open(src, encoding="utf-8").read()
    # Two links and two images get their href and src from the script; give them valid starting values for the HTML check.
    blank = "data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="
    for a, b in (('<a id=site target=_blank', '<a id=site href="https://richardbrooks.es/" target=_blank'),
                 ('<a id=home target=_blank', '<a id=home href="https://richardbrooks.es/" target=_blank'),
                 ('<img id=hero alt="">', f'<img id=hero src="{blank}" alt="">'), ('<img id=big alt="">', f'<img id=big src="{blank}" alt="">'),
                 # The story text slid in from 15% opacity, so it failed the contrast check mid-animation: keep the slide, drop the fade.
                 ('@keyframes fade{from{opacity:.15;transform:translateY(9px)}', '@keyframes fade{from{transform:translateY(9px)}')):
        s = s.replace(a, b, 1)
    if 'property="og:title"' in s:
        open(src, "w", encoding="utf-8").write(s)
        return
    t, d, p = "Richard Brooks: interactive CV", "Richard Brooks's career as an interactive atlas and an exploded racket: tennis, padel, coaching and leadership.", "cv/studio/live/"
    tags = (f'<meta name="description" content="{d}"><meta property="og:type" content="website"><meta property="og:site_name" content="Richard Brooks">'
            f'<meta property="og:locale" content="en_GB"><meta property="og:url" content="{U}{p}"><meta property="og:title" content="{t}">'
            f'<meta property="og:description" content="{d}"><meta property="og:image" content="{CARD}"><meta property="og:image:type" content="image/jpeg">'
            f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Richard Brooks">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}">'
            f'<meta name="twitter:image" content="{CARD}"><link rel="canonical" href="{U}{p}">')
    s = s.replace("</title>", "</title>" + tags, 1)
    open(src, "w", encoding="utf-8").write(s)
    print("tagged", src)


if __name__ == "__main__":
    write("site/cv/studio/index.html", page())
    live()
