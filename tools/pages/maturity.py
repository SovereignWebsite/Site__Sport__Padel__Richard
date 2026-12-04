#!/usr/bin/env python3
"""Generate site/maturity/: where this site stands on design.b's maturity model (M0 to M8) and design rating (0 to 5).
Run from the repository root: python3 tools/pages/maturity.py. Rated by the keeper; design.b's own rating replaces it."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import head, footer, FAMILY, write

RATED = "4 December 2026"
BY = "design.b (round 3, design.agents.sovereignweb.site), with the keeper's evidence"
LEVELS = [
    ("M0", "Requested", "met", "The request: requests/2026-12-03__richard/site.json in SovereignWebsite__IaC, with Richard's consent through Dinis Cruz and design.b named as designer. The brief: docs/keeper/brief.md here, hosted by design.b as docs/briefs/richard.md."),
    ("M1", "Scaffold", "met", "Address, /start/, /agents/, /llms.txt and /admin/ answer 200; version chip on every page; the site's own share card; registered in design.b's ratings.json on 4 December 2026."),
    ("M2", "First pass", "partly", "A draft line is on every design. Only Richard's first name and role are published, on purpose: the request allows only what Richard has published or tells Dinis. Dinis can: say which of Richard's details may be published."),
    ("M3", "Five designs", "met", "Five ideas, each rebuilding the page, in five languages, with a chooser panel on every design and at /designs/. design.b rated 3 in round 1; personas told the five apart."),
    ("M4", "Deliverable", "met (design.b)", "design.b rated the site 4 in round 3 on 4 December 2026, on The Draw: four of five personas at look 4 or more in two runs in a row, three would show it to a friend, axe clean in 24 views, every design under 8,000 px on a phone. Still missing from M4's fuller description: real imagery (Richard's photos)."),
    ("M5", "Owner-approved", "not yet", "Richard's own recorded yes, after seeing the site, correcting the facts and picking a design. Every persona still says no to getting in touch, for want of a contact route and proof. Richard can: choose at /designs/."),
    ("M6", "Handed over", "not yet", "The repository in Richard's own GitHub, through /start/."),
    ("M7", "Owner-grown", "not yet", "Richard's own changes in three separate weeks."),
    ("M8", "Professional", "not yet", "Credited professional work, Richard's own domain, a named partner or budget."),
]
RATING = [
    ("0 Broken", "met", "No cookies, no tracking, no sideways scroll at 390 px in any design or language."),
    ("1 Works", "met", "Everything present and readable; no text under 16 px."),
    ("2 Clean", "met", "axe-core finds nothing in any view; Esc closes every menu; reading order matches the page."),
    ("3 Consistent", "met", "Five designs, one chosen for the home page, a chooser that passes guidelines 2a (design.b, round 2)."),
    ("4 Good", "met (design.b)", "Signed off on The Draw in round 3 (4 December 2026). Scouting Report and Passport are each one run from 4."),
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
    return s.split()[0].replace("(", "")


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
<p>Measured on the maturity model (M0 to M8) and the design rating (0 to 5) that design.b made for every Sovereign Website. A site sits at the highest level whose evidence it fully meets; each level needs everything below it. Rated on {RATED} by {BY}.</p>
<div class="sum"><p><strong>design.b's rating: M4, design rating 4</strong>, on The Draw, in round 3 on 4 December 2026, three rounds from the baseline. What is still missing is content, not design: a way to reach Richard, proof, and Richard's photos, all of which wait on Richard through Dinis. M5 is Richard's own yes.</p></div>
<h2>Next steps</h2>
<ol><li>Dinis can give a public contact route for Richard and say which of Richard's details and photos may be published (completes M2 and M4's imagery).</li>
<li>Keep The Draw at 4; bring Scouting Report and Passport to 4 in design.b's next run.</li>
<li>Richard can see the site and choose a design at <a href="/designs/">/designs/</a> (M5).</li></ol>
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
