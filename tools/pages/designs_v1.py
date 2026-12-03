#!/usr/bin/env python3
"""Generate three design directions for richard.padel.sport.sovereignweb.site under site/designs/.
Run from the repository root. Content is placeholder only: no facts about Richard."""
import os

U = "https://richard.padel.sport.sovereignweb.site/"
CARD = U + "assets/share/card-1200x630.jpg"
EMBED = '<script src="https://padel.sport.sovereignweb.site/studio/embed.js" defer></script>'

FAMILY_CSS = """.family-credit{--fam-fg:var(--family-fg,#5a5a5a);--fam-strong:var(--family-fg-strong,#111);--fam-bg:var(--family-bg,#fff);
  position:absolute;top:var(--family-top,.4rem);right:var(--family-right,.75rem);z-index:50;font-size:.75rem;line-height:1.4}
.family-credit summary{display:inline-flex;align-items:center;gap:.3rem;cursor:pointer;color:var(--fam-fg);list-style:none;min-height:24px;padding:.15rem .3rem;border-radius:4px}
.family-credit summary::-webkit-details-marker{display:none}
.family-credit summary::after{content:"";width:.35rem;height:.35rem;border:solid currentColor;border-width:0 1px 1px 0;transform:rotate(45deg) translateY(-2px)}
.family-credit summary:hover,.family-credit summary:focus-visible,.family-credit[open] summary{color:var(--fam-strong)}
.family-credit ul{position:absolute;right:0;top:100%;margin:.25rem 0 0;padding:.35rem 0;list-style:none;min-width:11rem;
  background:var(--fam-bg);border:1px solid rgba(127,127,127,.3);border-radius:6px;box-shadow:0 4px 16px rgba(0,0,0,.12)}
.family-credit a{display:block;padding:.3rem .8rem;min-height:24px;color:var(--fam-fg);text-decoration:none}
.family-credit a:hover,.family-credit a:focus-visible{color:var(--fam-strong);background:rgba(127,127,127,.1)}
.family-credit .family-gap{border-bottom:1px solid rgba(127,127,127,.25);padding-bottom:.3rem;margin-bottom:.3rem}
[data-family-credit="off"] .family-credit{display:none}
@media print{.family-credit{display:none}}
.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:1rem;z-index:60;background:#fff;color:#000;padding:.3rem .6rem}
footer a,main a{overflow-wrap:anywhere}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}body{margin:0}
.preview-note{font-size:.85rem;padding:.55rem 1rem;text-align:center}
@media (prefers-reduced-motion:reduce){.moving{display:none}}"""

FAMILY = """<details class="family-credit">
  <summary>Sovereign Website</summary>
  <ul>
    <li><a href="/start/">Start here</a></li>
    <li><a href="/agents/">Use with your AI</a></li>
    <li class="family-gap"><a href="/admin/">How this site was made</a></li>
    <li><a href="https://sovereignwebsite.ai/">Sovereign Website</a></li>
    <li><a href="https://sovereignwebsite.org/">Principles</a></li>
    <li><a href="https://sovereignwebsite.site/">Hosted</a></li>
    <li><a href="https://hub.sovereignweb.site/">Hub</a></li>
    <li><a href="https://agents.sovereignweb.site/">Agents</a></li>
    <li><a href="https://vault.sovereignwebsite.site/">Vault</a></li>
    <li><a href="https://agenticcells.ai/">AgentiCCells</a></li>
    <li><a href="https://riskmandate.ai/">RiskMandate</a></li>
    <li><a href="https://newsroom.sgit.ai/">Newsroom</a></li>
  </ul>
</details>"""

SITE_LINKS = """<nav class="site-links" aria-label="About this site">
  <a href="/start/">Start here</a>
  <a href="/agents/">Use with your AI</a>
  <a href="/admin/">How this site was made</a>
  <a href="/policy/">How this site is governed</a>
</nav>"""

NOTE = ('<aside aria-label="Design preview"><p class="preview-note">Design preview, one of three. The wording is placeholder: nothing here is a claim about Richard. '
        '<a href="/designs/">Compare the designs</a></p></aside>')


def head(title, desc, path, css):
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Richard, padel coach">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{U}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{CARD}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Richard, padel coach">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{CARD}">
<link rel="canonical" href="{U}{path}">
<style>
{FAMILY_CSS}
{css}
</style>
</head>
"""


def court(cls, ball=True, labels=False):
    """A padel court seen from above: 20 m by 10 m, drawn 200 by 100. Service lines 6.95 m from the net."""
    b = ""
    if ball:
        b = """<g class="moving">
    <path id="rally-{c}" d="M38 70 Q100 -6 166 30 Q120 60 52 34 Q90 92 160 72" fill="none"/>
    <circle r="2.6" class="ball"><animateMotion dur="6s" repeatCount="indefinite" rotate="auto"><mpath href="#rally-{c}"/></animateMotion></circle>
  </g>""".replace("{c}", cls)
    lab = ""
    if labels:
        lab = """<text x="15" y="53" class="lab">A</text><text x="185" y="53" class="lab">B</text>"""
    return f"""<svg class="court {cls}" viewBox="-6 -6 212 112" role="img" aria-label="A padel court seen from above">
  <rect x="0" y="0" width="200" height="100" class="surface"/>
  <g class="lines">
    <rect x="0" y="0" width="200" height="100"/>
    <line x1="30.5" y1="0" x2="30.5" y2="100"/><line x1="169.5" y1="0" x2="169.5" y2="100"/>
    <line x1="30.5" y1="50" x2="169.5" y2="50"/>
  </g>
  <line x1="100" y1="-4" x2="100" y2="104" class="net"/>
  {lab}
  {b}
</svg>"""


SECTIONS = [
    ("Coaching", "What Richard offers, for whom and where. This appears once Richard has agreed the wording."),
    ("Plays", "Animated plays, step by step. For now, examples from the Padel Studio library, not Richard's own."),
    ("Get in touch", "A public way to reach Richard, added once Richard chooses one. No private details on this site."),
]


def plays_block(theme):
    return f'<div data-padel-play="serve-and-move-in" data-theme="{theme}" data-view="top"></div>'


# ---------------------------------------------------------------- A: Centre Court
A_CSS = """:root{--bg:#0c2740;--bg2:#123553;--fg:#f3f6fa;--muted:#bfcddb;--accent:#e4f04e;--line:rgba(255,255,255,.18);
  --family-fg:#c9d5e1;--family-fg-strong:#fff;--family-bg:#0c2740;--family-top:2rem}
body{background:var(--bg);color:var(--fg);font:18px/1.6 "Avenir Next","Segoe UI",system-ui,-apple-system,sans-serif}
a{color:var(--accent)}
.preview-note{background:#081b2d;color:var(--muted)}
.top{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem 1.5rem;max-width:72rem;margin:0 auto;padding:2.6rem 1.25rem 0}
.top .name{font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:var(--fg);text-decoration:none}
.top .name span{color:var(--accent)}
.own{display:flex;gap:1.25rem;margin-left:auto;font-size:.95rem}.own a{color:var(--fg);text-decoration:none;font-weight:600}
.own a:hover,.own a:focus-visible{color:var(--accent)}
main{max-width:72rem;margin:0 auto;padding:0 1.25rem 4rem}
.hero{display:grid;grid-template-columns:1.05fr 1fr;gap:2.5rem;align-items:center;padding:4rem 0 3rem}
.kicker{display:inline-block;font-weight:700;font-size:.8rem;letter-spacing:.2em;text-transform:uppercase;color:var(--bg);background:var(--accent);padding:.2rem .6rem;border-radius:3px}
h1{font:900 clamp(3rem,9vw,6.4rem)/.92 "Avenir Next Condensed","Arial Narrow","Roboto Condensed",system-ui,sans-serif;text-transform:uppercase;letter-spacing:-.01em;margin:1rem 0 1.2rem}
h1 em{font-style:normal;color:var(--accent);display:block}
.lede{color:var(--muted);font-size:1.15rem;max-width:30rem;margin:0 0 1.6rem}
.cta{display:inline-flex;align-items:center;gap:.6rem;background:var(--accent);color:#0c2740;font-weight:800;text-decoration:none;padding:.8rem 1.3rem;border-radius:999px}
.cta:hover,.cta:focus-visible{background:#fff}
.court{width:100%;height:auto;display:block;filter:drop-shadow(0 30px 40px rgba(0,0,0,.35))}
.court .surface{fill:#1b5e8c}.court .lines{fill:none;stroke:#fff;stroke-width:1}
.court .net{stroke:#fff;stroke-width:2.2;stroke-dasharray:1.5 1.2}
.court .moving path{stroke:rgba(228,240,78,.35);stroke-width:.7;stroke-dasharray:2 2}
.court .ball{fill:var(--accent)}
.zones{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-top:2px solid var(--fg);margin-top:1rem}
.zone{padding:1.6rem 1.4rem 1.8rem;border-right:1px solid var(--line)}.zone:last-child{border-right:0}
.zone .n{font:800 .85rem/1 ui-monospace,Menlo,monospace;color:var(--accent);letter-spacing:.1em}
.zone h2{font-size:1.5rem;margin:.6rem 0 .4rem;text-transform:uppercase;letter-spacing:.03em}
.zone p{color:var(--muted);margin:0}
.feature{display:grid;grid-template-columns:1fr 1.3fr;gap:2.5rem;align-items:start;margin:4.5rem 0 2rem;background:var(--bg2);border-radius:18px;padding:2.2rem}
.feature h2{font:900 clamp(2rem,4.5vw,3rem)/1 "Avenir Next Condensed","Arial Narrow",system-ui,sans-serif;text-transform:uppercase;margin:0 0 1rem}
.feature p{color:var(--muted)}
.tag{font-size:.85rem;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:.15rem .6rem;display:inline-block}
footer{border-top:1px solid var(--line);margin-top:3rem;padding-top:1.2rem;font-size:.85rem;color:var(--muted)}
.site-links{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;margin-bottom:.8rem;font-size:.95rem}.site-links a{font-weight:600}
@media (max-width:52rem){.hero,.feature{grid-template-columns:1fr}.zones{grid-template-columns:1fr}.zone{border-right:0;border-bottom:1px solid var(--line)}.own{margin:0;width:100%}.feature{padding:1.4rem}}"""


def page_a():
    zones = "".join(f'<section class="zone" id="z{i}"><div class="n">0{i}</div><h2>{t}</h2><p>{d}</p></section>\n'
                    for i, (t, d) in enumerate(SECTIONS, 1))
    body = f"""<body>
<a class="skip" href="#main">Skip to content</a>
{FAMILY}
{NOTE}
<header class="top">
  <a class="name" href="/">Richard <span>/</span> Padel</a>
  <nav class="own" aria-label="This site"><a href="#coaching">Coaching</a><a href="/plays/">Plays</a><a href="#z3">Get in touch</a></nav>
</header>
<main id="main">
<div class="hero">
  <div>
    <span class="kicker">Padel coach</span>
    <h1>Richard <em>on court</em></h1>
    <p class="lede">A short line in Richard's own words about how Richard coaches, once agreed. This design leads with the court itself: lines, net and the yellow of the ball.</p>
    <a class="cta" href="/plays/">See the plays <span aria-hidden="true">&#8594;</span></a>
  </div>
  {court("a")}
</div>
<div class="zones" id="coaching">
{zones}</div>
<section class="feature">
  <div>
    <span class="tag">Illustrative example</span>
    <h2>Serve, then take the net</h2>
    <p>Each play runs on the court, step by step. Richard's own plays replace the library examples once Richard has drawn and approved them.</p>
  </div>
  {plays_block("broadcast")}
</section>
<footer>
{SITE_LINKS}
A sovereign website, made with the <a href="https://sovereignwebsite.org/">open pattern</a>. Source: <a href="https://github.com/SovereignWebsite/Site__Sport__Padel__Richard">github.com/SovereignWebsite/Site__Sport__Padel__Richard</a>.</footer>
</main>
{EMBED}
</body>
</html>
"""
    return head("Design A, Centre Court: Richard, padel coach", "Design preview A: bold court lines, deep blue and ball yellow.", "designs/centre-court/", A_CSS) + body


# ---------------------------------------------------------------- B: Coach's Board
B_CSS = """:root{--bg:#1d3329;--fg:#f2efe4;--muted:#cdd2c5;--accent:#f3d36b;--chalk:rgba(242,239,228,.85);--line:rgba(242,239,228,.22);
  --family-fg:#d7dbcf;--family-fg-strong:#fff;--family-bg:#1d3329;--family-top:2rem}
body{color:var(--fg);font:18px/1.65 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
  background:radial-gradient(ellipse at 30% 10%,#25423a 0%,transparent 60%),radial-gradient(ellipse at 80% 90%,#223a30 0%,transparent 55%),var(--bg)}
a{color:var(--accent)}
.preview-note{background:#14241d;color:var(--muted);font-family:system-ui,sans-serif}
.frame{max-width:62rem;margin:2.6rem auto 0;border:10px solid #6b4a2f;border-radius:6px;box-shadow:inset 0 0 60px rgba(0,0,0,.35),0 10px 30px rgba(0,0,0,.3)}
.top{display:flex;flex-wrap:wrap;align-items:baseline;gap:.5rem 1.5rem;padding:1.4rem 2rem 0}
.top .name{font-style:italic;font-size:1.3rem;color:var(--fg);text-decoration:none}
.own{display:flex;gap:1.25rem;margin-left:auto;font-family:system-ui,sans-serif;font-size:.95rem}.own a{color:var(--fg)}
main{padding:0 2rem 2.5rem}
.hero{text-align:center;padding:3rem 0 1.5rem}
.date{font-family:"Bradley Hand","Segoe Print","Comic Sans MS",cursive;color:var(--accent);font-size:1.1rem}
h1{font-weight:400;font-size:clamp(2.6rem,7vw,4.6rem);line-height:1.05;margin:.4rem 0 .6rem}
h1 .u{background:linear-gradient(transparent 82%,rgba(243,211,107,.55) 82%,rgba(243,211,107,.55) 92%,transparent 92%)}
.lede{color:var(--muted);max-width:34rem;margin:0 auto 1rem;font-size:1.12rem}
.court{width:100%;max-width:40rem;height:auto;display:block;margin:1.5rem auto 0}
.court .surface{fill:none}.court .lines{fill:none;stroke:var(--chalk);stroke-width:.9;stroke-linecap:round;stroke-dasharray:60 1.2 30 .8}
.court .net{stroke:var(--chalk);stroke-width:1.4;stroke-dasharray:2 1.6}
.court .lab{fill:var(--accent);font:700 9px "Bradley Hand","Segoe Print",cursive}
.court .moving path{stroke:var(--accent);stroke-width:.8;stroke-dasharray:3 2.5;opacity:.8}
.court .ball{fill:var(--accent)}
.notes{display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem;margin:3rem 0 1rem;list-style:none;padding:0}
.notes li{border-top:2px dashed var(--line);padding-top:1rem}
.notes h2{font-weight:400;font-style:italic;font-size:1.6rem;margin:0 0 .3rem}
.notes h2 span{font-family:"Bradley Hand","Segoe Print",cursive;color:var(--accent);font-style:normal;margin-right:.4rem}
.notes p{color:var(--muted);margin:0}
.board-play{margin:3rem 0 0;padding:1.5rem;border:2px dashed var(--line);border-radius:10px}
.board-play h2{font-weight:400;font-style:italic;font-size:1.8rem;margin:0 0 .4rem}
.board-play p{color:var(--muted)}
footer{max-width:62rem;margin:0 auto;padding:1.5rem 1rem 3rem;font-size:.85rem;color:var(--muted);font-family:system-ui,sans-serif}
.site-links{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;margin-bottom:.8rem;font-size:.95rem}.site-links a{font-weight:600}
@media (max-width:46rem){.frame{border-width:6px;margin:2.4rem .5rem 0}.top,main{padding-left:1rem;padding-right:1rem}.notes{grid-template-columns:1fr}.own{margin:0;width:100%}}"""


def page_b():
    notes = "".join(f'<li><h2><span>{i}.</span>{t}</h2><p>{d}</p></li>\n' for i, (t, d) in enumerate(SECTIONS, 1))
    body = f"""<body>
<a class="skip" href="#main">Skip to content</a>
{FAMILY}
{NOTE}
<div class="frame">
<header class="top">
  <a class="name" href="/">Richard, padel coach</a>
  <nav class="own" aria-label="This site"><a href="#notes">Coaching</a><a href="/plays/">Plays</a><a href="#notes">Get in touch</a></nav>
</header>
<main id="main">
<div class="hero">
  <div class="date">Today's session</div>
  <h1>Every point starts <span class="u">on the board</span></h1>
  <p class="lede">This design is the coach's tactics board: chalk lines, arrows and plays drawn by hand. Richard's own words go here, once agreed.</p>
  {court("b", labels=True)}
</div>
<ul class="notes" id="notes">
{notes}</ul>
<section class="board-play">
  <h2>Serve and move to the net</h2>
  <p>An illustrative play from the Padel Studio library, drawn in chalk. Richard's own replace it once approved.</p>
  {plays_block("chalk")}
</section>
</main>
</div>
<footer>
{SITE_LINKS}
A sovereign website, made with the <a href="https://sovereignwebsite.org/">open pattern</a>. Source: <a href="https://github.com/SovereignWebsite/Site__Sport__Padel__Richard">github.com/SovereignWebsite/Site__Sport__Padel__Richard</a>.</footer>
{EMBED}
</body>
</html>
"""
    return head("Design B, Coach's Board: Richard, padel coach", "Design preview B: a chalk tactics board, hand-drawn lines and plays.", "designs/coachs-board/", B_CSS) + body


# ---------------------------------------------------------------- C: Clay Journal
C_CSS = """:root{--bg:#f6f1e7;--fg:#1c1a16;--muted:#55514a;--accent:#a3421f;--line:#d9cfbd;--family-top:2rem}
@media (prefers-color-scheme:dark){:root{--bg:#1a1815;--fg:#efe9dd;--muted:#bdb5a6;--accent:#f08a62;--line:#3a352d;--family-bg:#1a1815;--family-fg:#bdb5a6;--family-fg-strong:#fff}}
body{background:var(--bg);color:var(--fg);font:19px/1.65 "Iowan Old Style","Charter","Georgia",serif}
a{color:var(--accent)}
.preview-note{border-bottom:1px solid var(--line);color:var(--muted);font-family:system-ui,sans-serif}
.top{display:grid;grid-template-columns:1fr auto 1fr;align-items:end;max-width:68rem;margin:0 auto;padding:2.6rem 1.25rem .8rem;border-bottom:3px double var(--fg)}
.top .vol{font:600 .75rem/1.2 system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--muted)}
.top .name{font-size:1.9rem;font-weight:700;letter-spacing:.02em;color:var(--fg);text-decoration:none;text-align:center}
.own{display:flex;gap:1.1rem;justify-content:flex-end;font:600 .9rem system-ui,sans-serif}.own a{color:var(--fg);text-decoration:none}
.own a:hover,.own a:focus-visible{color:var(--accent);text-decoration:underline}
main{max-width:68rem;margin:0 auto;padding:0 1.25rem 4rem}
.hero{display:grid;grid-template-columns:1.4fr 1fr;gap:3rem;padding:3.5rem 0 2.5rem;border-bottom:1px solid var(--line)}
.eyebrow{font:700 .78rem/1 system-ui,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:var(--accent)}
h1{font-size:clamp(2.6rem,6.5vw,4.8rem);line-height:1.02;font-weight:400;letter-spacing:-.015em;margin:.8rem 0 1.2rem}
h1 i{color:var(--accent)}
.lede{font-size:1.2rem;color:var(--muted);margin:0}
.lede::first-letter{float:left;font-size:3.6rem;line-height:.85;padding:.35rem .5rem 0 0;color:var(--accent)}
.aside{border-left:1px solid var(--line);padding-left:2rem;display:flex;flex-direction:column;justify-content:space-between;gap:1.5rem}
.court{width:100%;height:auto;display:block}
.court .surface{fill:#c8643c}.court .lines{fill:none;stroke:#fbf6ec;stroke-width:1.1}.court .net{stroke:#1c1a16;stroke-width:1.8}
.court .moving path{stroke:none}.court .ball{fill:#e6ef5a;stroke:#1c1a16;stroke-width:.5}
.caption{font:italic .9rem/1.4 Georgia,serif;color:var(--muted);margin:0}
.cols{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5rem;padding:2.5rem 0;border-bottom:1px solid var(--line)}
.cols h2{font-size:1.45rem;font-weight:700;margin:.5rem 0 .4rem}
.cols .num{font:700 .8rem system-ui,sans-serif;letter-spacing:.15em;color:var(--accent)}
.cols p{color:var(--muted);margin:0}
.spread{display:grid;grid-template-columns:1fr 1.4fr;gap:3rem;padding:3rem 0}
.spread h2{font-size:2.2rem;font-weight:400;line-height:1.1;margin:.6rem 0 1rem}
.spread p{color:var(--muted)}
blockquote{margin:1.5rem 0 0;padding-left:1rem;border-left:3px solid var(--accent);font-style:italic;color:var(--fg)}
footer{border-top:3px double var(--fg);padding-top:1.2rem;font:.85rem/1.6 system-ui,sans-serif;color:var(--muted)}
.site-links{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;margin-bottom:.8rem;font-size:.95rem}.site-links a{font-weight:600}
@media (max-width:52rem){.top{grid-template-columns:1fr;text-align:center;gap:.6rem}.own{justify-content:center}.hero,.spread,.cols{grid-template-columns:1fr}.aside{border-left:0;padding-left:0}}"""


def page_c():
    cols = "".join(f'<section><div class="num">No. {i}</div><h2>{t}</h2><p>{d}</p></section>\n'
                   for i, (t, d) in enumerate(SECTIONS, 1))
    body = f"""<body>
<a class="skip" href="#main">Skip to content</a>
{FAMILY}
{NOTE}
<header class="top">
  <span class="vol">The padel notebook</span>
  <a class="name" href="/">Richard</a>
  <nav class="own" aria-label="This site"><a href="#coaching">Coaching</a><a href="/plays/">Plays</a><a href="#coaching">Contact</a></nav>
</header>
<main id="main">
<div class="hero">
  <div>
    <div class="eyebrow">Padel coach</div>
    <h1>The game, <i>one point</i> at a time</h1>
    <p class="lede">This design reads like a well-made club journal: warm paper, clay court and room for Richard's own words, set at the length Richard chooses once agreed.</p>
  </div>
  <div class="aside">
    {court("c")}
    <p class="caption">Fig. 1. A padel court from above: 20 by 10 metres, glass at each end.</p>
  </div>
</div>
<div class="cols" id="coaching">
{cols}</div>
<section class="spread">
  <div>
    <div class="eyebrow">From the notebook</div>
    <h2>Serve and move to the net</h2>
    <p>An illustrative play from the Padel Studio library. Richard's own plays take its place once Richard has drawn and approved them.</p>
    <blockquote>A short quote from Richard could sit here, in Richard's own words, if Richard wishes.</blockquote>
  </div>
  {plays_block("print")}
</section>
<footer>
{SITE_LINKS}
A sovereign website, made with the <a href="https://sovereignwebsite.org/">open pattern</a>. Source: <a href="https://github.com/SovereignWebsite/Site__Sport__Padel__Richard">github.com/SovereignWebsite/Site__Sport__Padel__Richard</a>.</footer>
</main>
{EMBED}
</body>
</html>
"""
    return head("Design C, Clay Journal: Richard, padel coach", "Design preview C: an editorial club journal on warm paper with a clay court.", "designs/clay-journal/", C_CSS) + body


# ---------------------------------------------------------------- index
I_CSS = """:root{--bg:#fbfaf7;--fg:#1d1d1b;--muted:#5d5c57;--accent:#2f6b4f;--line:#e4e1d8;--family-top:2rem}
@media (prefers-color-scheme:dark){:root{--bg:#141513;--fg:#ecebe6;--muted:#a8a69e;--accent:#7fc3a0;--line:#2c2d29;--family-bg:#1c1c1c;--family-fg:#b5b5b5;--family-fg-strong:#fff}}
body{background:var(--bg);color:var(--fg);font:18px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--accent)}
main{max-width:64rem;margin:0 auto;padding:4rem 1.25rem}
.mark{font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:600}
h1{font-size:clamp(2rem,6vw,3rem);line-height:1.1;margin:.4rem 0 1rem}
p{color:var(--muted)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem;margin:2.5rem 0;list-style:none;padding:0}
.card{display:block;border:1px solid var(--line);border-radius:14px;overflow:hidden;text-decoration:none;color:var(--fg);height:100%}
.card:hover,.card:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.swatch{display:block;padding:1.2rem;aspect-ratio:16/10}
.swatch .court{width:100%;height:auto}
.s-a{background:#0c2740}.s-a .surface{fill:#1b5e8c}.s-a .lines{fill:none;stroke:#fff;stroke-width:1.2}.s-a .net{stroke:#fff;stroke-width:2}.s-a .ball{fill:#e4f04e}.s-a .moving path{fill:none}
.s-b{background:#1d3329}.s-b .surface{fill:none}.s-b .lines{fill:none;stroke:#f2efe4;stroke-width:1;stroke-dasharray:60 1.2 30 .8}.s-b .net{stroke:#f2efe4;stroke-dasharray:2 1.6}.s-b .lab{fill:#f3d36b;font:700 9px cursive}
.s-c{background:#f6f1e7}.s-c .surface{fill:#c8643c}.s-c .lines{fill:none;stroke:#fbf6ec;stroke-width:1.1}.s-c .net{stroke:#1c1a16;stroke-width:1.8}
.card .txt{display:block;padding:1rem 1.2rem 1.3rem}
.card strong{display:block;font-size:1.2rem}
.card .d{display:block;color:var(--muted);font-size:.95rem;margin-top:.3rem}
footer{margin-top:3rem;padding-top:1rem;border-top:1px solid var(--line);font-size:.85rem;color:var(--muted)}
.site-links{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;margin-bottom:.8rem;font-size:.95rem}.site-links a{font-weight:600}
@media (max-width:52rem){.grid{grid-template-columns:1fr}}"""


def page_index():
    cards = [
        ("centre-court", "s-a", "A. Centre Court", "Bold and athletic. Deep court blue, white lines, the yellow of the ball, big condensed type. Feels like match day.", court("ia", ball=False)),
        ("coachs-board", "s-b", "B. Coach's Board", "Warm and teaching-led. A chalk tactics board with hand-drawn lines; plays shown in chalk. Feels like the session itself.", court("ib", ball=False, labels=True)),
        ("clay-journal", "s-c", "C. Clay Journal", "Calm and editorial. Warm paper, a clay court, serif type and room for longer writing. Feels like a respected coach's notebook.", court("ic", ball=False)),
    ]
    li = "".join(f'<li><a class="card" href="/designs/{slug}/"><span class="swatch {cls}">{svg}</span><span class="txt"><strong>{t}</strong><span class="d">{d}</span></span></a></li>\n'
                 for slug, cls, t, d, svg in cards)
    body = f"""<body>
<a class="skip" href="#main">Skip to content</a>
{FAMILY}
<main id="main">
<div class="mark">Design previews</div>
<h1>Three designs for Richard's site</h1>
<p>Three directions for the look of this site. Each one is a full home page with placeholder wording: none of it is a claim about Richard, and none uses a photo or likeness. Each shows an illustrative play from the Padel Studio. No web fonts, no cookies, no tracking.</p>
<p>Pick one, or mix them (say, the colours of one with the type of another). The chosen design then becomes the home page, with the words Richard agrees.</p>
<ul class="grid">
{li}</ul>
<footer>
{SITE_LINKS}
A sovereign website, made with the <a href="https://sovereignwebsite.org/">open pattern</a>. Source: <a href="https://github.com/SovereignWebsite/Site__Sport__Padel__Richard">github.com/SovereignWebsite/Site__Sport__Padel__Richard</a>.</footer>
</main>
</body>
</html>
"""
    return head("Design previews: Richard, padel coach", "Three design directions for Richard's padel coaching site, to choose from.", "designs/", I_CSS) + body


for path, html in [("site/designs/index.html", page_index()), ("site/designs/centre-court/index.html", page_a()),
                   ("site/designs/coachs-board/index.html", page_b()), ("site/designs/clay-journal/index.html", page_c())]:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(html)
    print("wrote", path)
