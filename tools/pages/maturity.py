#!/usr/bin/env python3
"""Generate site/maturity/: where this site stands on design.b's maturity model (M0 to M8) and design rating (0 to 5).
Run from the repository root: python3 tools/pages/maturity.py. Rated by the keeper; design.b's own rating replaces it."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import head, footer, FAMILY, write

RATED = "4 December 2026"
LEVELS = [
    ("M0", "Requested", "partly", "The request exists: requests/2026-12-03__richard/site.json in SovereignWebsite__IaC, with Richard's consent recorded through Dinis Cruz and design.b named as designer. The one-page design brief is written (docs/keeper/brief.md here). Missing: design.b has not yet registered the site or hosted the brief, and the request has no design_brief field."),
    ("M1", "Scaffold", "partly", "The address, /start/, /agents/, /llms.txt and /admin/ answer 200; every page has the version chip; the share card is now the site's own (the Tactics Board). The padel hub links the site from its Coaches page. Missing: the entry in design.b's ratings.json, and the hub's /building/ page."),
    ("M2", "First pass", "not yet", "A draft notice is on every design page. But no fact about Richard beyond the first name and role is published, on purpose: the request says only what Richard has published or tells Dinis, and nothing until Dinis approves the exact version. Dinis can: say which of Richard's details may be published."),
    ("M3", "Five designs", "work done, not rated", "Five ideas, each rebuilding the page (Tactics Board, Passport, Scouting Report, The Draw, The Ticket), in five languages, with a visual chooser at /designs/ and the home page set to one of them with a Choose a design link. Missing: design.b's rating of 3 or more and a synthetic-user run showing the five can be told apart."),
    ("M4", "Deliverable", "not yet", "Needs real imagery (Richard's photos, with consent), light and dark designed in every design, design rounds to a signed-off 4, synthetic users who would show it to a friend in two runs in a row."),
    ("M5", "Owner-approved", "not yet", "Richard sees it, corrects the facts and picks a design. Richard can: choose at /designs/."),
    ("M6", "Handed over", "not yet", "The repository in Richard's own GitHub, through /start/."),
    ("M7", "Owner-grown", "not yet", "Richard's own changes in three separate weeks."),
    ("M8", "Professional", "not yet", "Credited professional work, Richard's own domain, a named partner or budget."),
]
RATING = [
    ("0 Broken", "met", "No cookies, no tracking, no sideways scroll at 390 px (measured on every design)."),
    ("1 Works", "met", "Everything present and readable."),
    ("2 Clean", "partly", "axe-core finds nothing on any page (tools/check.sh). Missing: light and dark both designed: each design has one colour scheme."),
    ("3 Consistent", "partly", "Five designs exist and one is chosen for the home page. Needs design.b's review of hierarchy and tokens."),
    ("4 Good", "not yet", "Hand checks, synthetic users, real imagery, the wow check against the reference sites."),
]
CSS = """:root{--bg:#fbfaf7;--fg:#1d1d1b;--muted:#5d5c57;--accent:#2f6b4f;--line:#e4e1d8;--ok:#1f7a45;--part:#8a5a00;--no:#6b6b66;--family-top:2.2rem}
@media (prefers-color-scheme:dark){:root{--bg:#141513;--fg:#ecebe6;--muted:#b0aea6;--accent:#7fc3a0;--line:#2c2d29;--ok:#6fd39a;--part:#f0b45a;--no:#a8a69e;--family-bg:#1c1c1c;--family-fg:#b5b5b5;--family-fg-strong:#fff}}
body{background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}a{color:var(--accent)}
main{max-width:56rem;margin:0 auto;padding:3.5rem 1.25rem 4rem}.mark{font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:700}
h1{font-size:clamp(2rem,5vw,2.8rem);line-height:1.1;margin:.4rem 0 1rem}h2{margin:2.5rem 0 .6rem}p,li{color:var(--muted)}p strong{color:var(--fg)}
.lv{display:grid;grid-template-columns:4.5rem 1fr;gap:.2rem 1rem;border-top:1px solid var(--line);padding:.9rem 0}
.lv b{font:800 1.4rem ui-monospace,Menlo,monospace}.lv h3{margin:0;font-size:1.1rem}.lv p{margin:.2rem 0 0}
.st{display:inline-block;font-size:.8rem;font-weight:700;border-radius:999px;padding:0 .55rem;margin-left:.4rem;border:1px solid currentColor}
.met{color:var(--ok)}.partly,.work{color:var(--part)}.not{color:var(--no)}
.sum{border:2px solid var(--line);border-radius:12px;padding:1rem 1.3rem}
footer{margin-top:3rem;padding-top:1rem;border-top:1px solid var(--line);font-size:.85rem;color:var(--muted)}
.site-links{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;margin-bottom:.8rem;font-size:.95rem}.site-links a{font-weight:600}
.top{display:flex;flex-wrap:wrap;gap:.5rem 1.5rem;max-width:56rem;margin:0 auto;padding:2.2rem 1.25rem 0}.top .name{font-weight:600;color:var(--fg);text-decoration:none}"""


def cls(s):
    return s.split()[0]


def page():
    lv = "".join(f'<div class="lv"><b>{a}</b><div><h3>{n}<span class="st {cls(s)}">{s}</span></h3><p>{e}</p></div></div>' for a, n, s, e in LEVELS)
    rt = "".join(f'<div class="lv"><b>{a.split()[0]}</b><div><h3>{a.split(" ", 1)[1]}<span class="st {cls(s)}">{s}</span></h3><p>{e}</p></div></div>' for a, s, e in RATING)
    body = f"""<body>
<a class="skip" href="#main">Skip to content</a>
{FAMILY}
<header class="top"><a class="name" href="/">Richard, padel coach</a><a href="/designs/">Designs</a><a href="/admin/">How this site was made</a></header>
<main id="main">
<div class="mark">Design maturity</div>
<h1>Where this site stands</h1>
<p>Measured on the maturity model (M0 to M8) and the design rating (0 to 5) that design.b made for every Sovereign Website. A site sits at the highest level whose evidence it fully meets; each level needs everything below it. Rated by the site's keeper on {RATED}, from the evidence below, until design.b rates it.</p>
<div class="sum"><p><strong>Rating: M0, partly met.</strong> The work for M3 (five designs and a chooser) is done, but M0 to M2 each miss a piece: design.b's registration, and the first facts about Richard, which wait for Dinis's word on what Richard agrees to publish. <strong>Design rating: not yet rated by design.b; the keeper's own estimate is 1, close to 2.</strong> The main design gap is light and dark in every design.</p></div>
<h2>Next steps</h2>
<ol><li>design.b registers the site, hosts the brief and runs round 1 on the five designs (completes M0 and M1, and the M3 rating).</li>
<li>Dinis can say which of Richard's details and photos may be published (moves to M2, then M4).</li>
<li>Light and dark in every design; real imagery; design rounds to a 4 (M4).</li>
<li>Richard can choose a design at <a href="/designs/">/designs/</a> (M5).</li></ol>
<h2>Maturity, level by level</h2>{lv}
<h2>Design rating, level by level</h2>{rt}
<p>Models: docs/maturity.md and docs/rating.md in SovereignWebsite/Site__Agent__Design. The brief: docs/keeper/brief.md in this repository.</p>
{footer()}
</main>
</body>
</html>
"""
    return head("Design maturity: Richard, padel coach", "Where Richard's site stands on the design maturity model and design rating, with the evidence.", "maturity/", CSS) + body


if __name__ == "__main__":
    write("site/maturity/index.html", page())
