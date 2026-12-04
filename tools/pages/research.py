#!/usr/bin/env python3
"""Generate site/admin/research/: a competitive and strategic analysis of padel coaches' websites.
Run from the repository root: python3 tools/pages/research.py
Every observation is from the public home page (and at most one linked page) as read on 3 December 2026.
No screenshots are published: each site is drawn as a wireframe of its structure, so no photo or likeness is copied."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import head, footer, FAMILY, write

READ = "3 and 4 December 2026"

# Each block: (label, kind) kind: "" plain, "good" learn from, "warn" avoid. Notes: (block index, kind, text)
SITES = [
    dict(id="pou", name="Marc Pou, padel coach", url="https://marcpoupadelcoach.com/", who="A professional player who coaches private lessons and camps in Mallorca.",
         model="Personal brand, local, in person", bg="#000000", fg="#f2ede4", acc="#d9a441",
         hero='"Padel lessons in Mallorca with Marc Pou"', cta='"Book your lesson" (WhatsApp)',
         blocks=["Header: Lessons, Camps, Sponsorship, ES / EN / DE, WhatsApp", "Hero: who, where, Book your lesson", "Lessons: single lesson, private camp",
                 "Camps in Mallorca", "How lessons work, what they cost, where", "Stat strip: rankings, 3 circuits, 2 languages", "What my players say: Google 5.0",
                 "Bio: coach and professional player", "FAQ: 8 questions", "Book: WhatsApp, Instagram"],
         notes=[(1, "good", "One line says who, what and where, with one action. A visitor knows in five seconds."),
                (5, "good", "Specific, checkable proof: named circuits and a regional ranking, not adjectives."),
                (8, "good", "An FAQ answers price and logistics questions before anyone has to ask."),
                (4, "warn", "No prices: \"Price on WhatsApp\". Every visitor must start a chat to learn the cost."),
                (6, "warn", "A star score but no player's words: the proof stays abstract.")],
         prices="No (WhatsApp)", book="WhatsApp only", proof="Rankings, circuits, Google 5.0 (16)", langs="ES, EN, DE", video="No", cookies="None seen"),
    dict(id="bellmont", name="Jorge Bellmont", url="https://bellmontpadel.academy/en/", who="An international coach: training in Valencia and clinics anywhere.",
         model="Personal brand, international, in person", bg="#f4f6fa", fg="#1b2333", acc="#1863dc",
         hero='"Jorge Bellmont": "From the first match to high performance."', cta='"Can I help you improve?"',
         blocks=["Header: Home, Jorge Bellmont, Valencia, International clinics, EN / ES", "Hero: name, tagline, Can I help you improve?", "Credentials slider",
                 "Two paths: Valencia | Clinics worldwide", "The Academy: Kuwait project", "Partner logos", "Testimonials from five countries", "Form: Tell me what you need"],
         notes=[(3, "good", "Two clear paths, each with its own page: stay local, or bring the coach to your club."),
                (2, "good", "Credentials with dates and places: national-team roles, FIP Academy committee."),
                (6, "good", "Testimonials from five countries sit right above the contact form."),
                (7, "warn", "One generic form; no prices, dates or calendar, so the visitor cannot self-qualify.")],
         prices="No", book="Contact form", proof="National teams, FIP role, 5 testimonials", langs="EN, ES", video="Yes", cookies="Banner"),
    dict(id="tps", name="The Padel School", url="https://thepadelschool.com/", who="Two former professional brothers running online coaching for players, coaches and clubs.",
         model="Brand, global, online membership", bg="#ffffff", fg="#2b2d31", acc="#9dd0ff",
         hero='"Improve Your Game / Elevate Your Coaching / Grow Your Club"', cta='"Find My Journey", "Start 7-Day Free Trial"',
         blocks=["Nav: Players, Coaches, Clubs, Free trial, Log in", "Hero: three audiences, Find My Journey", "Seasonal offer banner", "Press logos",
                 "Three doors: Player, Coach, Club", "Stats: 10,000+ players coached", "Online coaching (app mockup)", "Levels: beginner to advanced", "Testimonials",
                 "Coach and club programmes", "Blog, podcast, guide", "Newsletter"],
         notes=[(4, "good", "Every visitor picks a door: player, coach or club. Nobody reads what is not for them."),
                (7, "good", "Levels mapped to padel ratings: players find themselves at once."),
                (6, "good", "Prices on the membership page, with a free trial: no friction to start."),
                (8, "warn", "First-name-only testimonials, and one quote appears twice under two names."),
                (1, "warn", "A three-line headline for three audiences dilutes the promise.")],
         prices="Yes (£30 / £80 / £300)", book="Free trial, checkout", proof="Stats, press logos, partners", langs="EN", video="Yes", cookies="Banner"),
    dict(id="m3", name="M3 Padel Academy", url="https://m3padelacademy.com/", who="A Madrid academy whose founders coach professional players; camps, schools and online courses.",
         model="Institution, Spain and 17 countries, mixed", bg="#ffffff", fg="#15284a", acc="#cfd452",
         hero='"ELEVA TU PÁDEL AL MÁXIMO NIVEL" ("Raise your padel to the highest level")', cta='"+ INFO" on each card',
         blocks=["Shop, Blog, Virtual campus, EN, cart", "Menu with discounts on most items", "Hero: big condensed headline", "Programme cards: camps, competition, online, coaches",
                 "Schools: places full, waiting lists", "Online courses with prices", "Team", "Testimonials", "Values", "News", "Sponsor logos"],
         notes=[(3, "good", "Segmented by audience: \"for players of all levels\", \"for high-level players\"."),
                (5, "good", "Online courses show their price (from 9,99 euros): easy first purchase."),
                (4, "good", "\"Waiting list open\": scarcity, told honestly."),
                (2, "warn", "No primary action in the hero; the first decision is buried in cards."),
                (1, "warn", "Discount labels on nearly every menu item read as a shop, not a coach.")],
         prices="Online courses only", book="Info pages, shop", proof="Named pros, +260 titles (self-reported)", langs="ES, EN", video="Yes", cookies="Banner"),
    dict(id="ppc", name="Padel Pro Camp", url="https://www.padelprocamp.com/", who="Camps and personal training led by coaches of top players and former world number ones.",
         model="Team of stars, multi-city, in person", bg="#171717", fg="#ffffff", acc="#26bfa0",
         hero='"The world\'s padel improvement center."', cta='"Message us on WhatsApp", "Or book a private consultation"',
         blocks=["Banner: 2026 fully booked, join 2027 list", "Hero: promise, two actions", "Video: our essence", "Camps World Tour 2027", "Personalised training",
                 "Coach cards with rankings", "Photo grid", "Video, Google and Trustpilot reviews", "For clubs", "Find the training that fits"],
         notes=[(1, "good", "Two actions side by side: a quick chat, or a free 30-minute consultation."),
                (5, "good", "Coach credentials name the players coached and the rankings reached."),
                (7, "good", "Video testimonials: players speaking beat any quote."),
                (0, "warn", "The lead offer is a waiting list; dates \"not confirmed yet\"."),
                (3, "warn", "No prices anywhere on the page.")],
         prices="No", book="WhatsApp, free consultation", proof="World number ones, video reviews, Trustpilot 4.3 (9)", langs="EN", video="Yes", cookies="Banner"),
    dict(id="skool", name="Padel Skool", url="https://www.skool.com/padelskool/about", who="Two coaches running a paid online community on the Skool platform.",
         model="Personal duo, online community", bg="#f8f7f5", fg="#202124", acc="#f8d481",
         hero='"You watch the videos. You take the lessons. But what should you focus on?"', cta='"Start free trial"',
         blocks=["Group card: members, price, video", "Coach byline", "Problem, then system", "Coach credentials", "First 7 days, step by step",
                 "Match review in 30 days", "Every month includes", "Price: $29/month, cancel anytime", "Two member reviews"],
         notes=[(2, "good", "Opens with the player's real problem, not with the coach."),
                (4, "good", "The trial is four concrete steps: \"Tell Tore what frustrates you most.\""),
                (7, "good", "Price, trial and cancellation in one honest line."),
                (8, "warn", "Thin proof: two reviews and 51 members."),
                (0, "warn", "A rented platform: layout, brand and data belong to Skool, not the coaches.")],
         prices="Yes ($29/month)", book="Free trial, join", proof="Coach claims, 2 reviews", langs="EN", video="Yes", cookies="Banner"),
    dict(id="merlo", name="Luis Merlo, Academia Argentina de Pádel", url="https://academialuismerlo.ar/", who="An international coach's academy in Argentina: player training, coach courses, a shop.",
         model="Personal-name academy, Argentina, mixed", bg="#ffffff", fg="#1d1d1d", acc="#d30a0a",
         hero='"Luis Merlo, Academia Argentina de Pádel"', cta='"Ver más" ("See more"), "Registrarme"',
         blocks=["Long menu: 25 items incl. shop, video packs, congress", "Hero: name and academy", "Who we are", "Courses for coaches; camps for players",
                 "Franchises, official coaches", "Professional players squad", "Featured stories", "Sponsors with phone numbers", "Contact"],
         notes=[(3, "good", "Two audiences stated plainly: coaches who teach, players who train."),
                (5, "good", "A squad page: the professional players who train there, shown as proof."),
                (0, "warn", "25 menu items: the visitor has to work to find a way in."),
                (6, "warn", "Latest stories dated March 2023: an old news section says the site is not kept up.")],
         prices="Shop only", book="Account, cart, contact", proof="Pro squad, sponsors", langs="ES", video="Yes", cookies="Set"),
    dict(id="hellopadel", name="Hello Padel Academy, online platform", url="https://www.hellopadelacademy.com/", who="Calls itself the number 1 platform for padel players and coaches: lessons from professionals, structured training and coach certification.",
         model="Institution, international, online", bg="#000000", fg="#ffffff", acc="#ffdd00",
         hero='"Take Your Padel To a #DifferentLevel"', cta='"Unlock the full potential of your padel" (a sign-up)',
         blocks=["Header: Level up, Events, Coach, Certifications, sign in", "Hero: video, headline, one yellow button", "Why Hello Padel: five feature cards", "How the platform works",
                 "Your level: unlock levels, a quiz after each video", "Three products: Player, Live Sessions, Pro Lessons", "Learn from the best: three professional players",
                 "Official platform of four national federations (logos)", "Watch now: video carousel, 20+ free lessons", "Trusted by 20,000+ players: testimonials", "Coach certification, gift offer, app store codes"],
         notes=[(4, "good", "A short quiz after each video and a visible level give players a reason to come back."),
                (7, "good", "Federation logos are stronger outside proof than a player count."),
                (8, "good", "A free tier of lessons lowers the barrier before any price is asked."),
                (0, "warn", "The whole site is drawn on a canvas, with no text in its HTML: search engines, screen readers and link previews see only the title. It is why it did not load for us the first time.")],
         prices="No (not on the home page)", book="Sign up on the platform or its apps", proof="Federation logos, \"20,000+ players\", star-rated testimonials (no count)", langs="EN", video="Yes", cookies="Banner"),
    dict(id="jmb", name="JMB Padel Academy, Jordi Muñoz's academy in Alicante", url="https://www.jmbpadelacademy.com/", who="A full-time academy in Alicante led by its founder, Jordi Muñoz, with English-speaking coaches and more than 20 years of experience.",
         model="Personal brand, local, in person", bg="#090909", fg="#cdcdcd", acc="#0066ff",
         hero='"Vive la experiencia JMB Padel Academy en Alicante"', cta='"Empieza ahora" (the programmes page)',
         blocks=["Header: Programmes, About, Method, Partners, Blog, Contact, WhatsApp", "Hero: video, headline, one button", "Welcome: four promises", "Programmes: four cards",
                 "Train with Jordi Muñoz: private sessions", "Method and aims", "How we train: morning technique, afternoon tactics", "The founder's story",
                 "Testimonials: five slides", "Open a JMB academy at your club; contact form"],
         notes=[(6, "good", "A typical training day as two sessions, each saying what it covers, so a visitor can picture the week."),
                (4, "good", "Time with the founder himself is its own priced offer (130 euros an hour): the personal brand, sold directly."),
                (3, "warn", "Every programme card says only \"Request information\", though the programme pages do show prices (a premium week from 330 to 880 euros a player): the home page hides its own openness.")],
         prices="Yes, on programme pages (a week 330 to 880 euros a player; the founder 130 euros an hour)", book="WhatsApp, form, email or phone", proof="Founder's story, five testimonials", langs="ES, EN, IT", video="Yes", cookies="Banner (each tool named)"),
    dict(id="mejora", name="Mejora tu Pádel, Manu Martín's coaching site", url="https://mejoratupadel.com/", who="The site of Manuel Martín Reina, sports director of the Fuencarral Padel Club: clinics, tutorials and video analysis.",
         model="Personal brand, international, mixed", bg="#ffffff", fg="#444444", acc="#d63e2d",
         hero='"Find your best level."', cta='"View tutorials" (tutorials page); a second button to buy a pass',
         blocks=["Header: About me, Blog, Clinics, Video analysis, Tutorials, Events, Contact", "Hero: photo slider, headline, two buttons", "Three tiles: About me, Clinics, Tutorials",
                 "Video analysis: upload your videos, buy a pass", "Newsletter form", "Footer"],
         notes=[(3, "good", "Remote video analysis (you send clips, the coach sends corrections) is a clear way to coach players he cannot meet."),
                (1, "warn", "Machine-translated English on the buttons weakens a well-known coach's authority."),
                (3, "warn", "The button to buy a pass leads to a shop page that is not finished yet."),
                (2, "warn", "No proof on the home page: no record, players or reviews.")],
         prices="No (shop page unfinished)", book="Shop button, contact form", proof="None on the home page", langs="ES, EN", video="No", cookies="Banner"),
    dict(id="ppa", name="Premier Padel Academy, the tour's own academy", url="https://www.premierpadel.academy/en", who="The official academy of the Premier Padel tour: camps, clinics and experiences around the world.",
         model="Institution, international, in person", bg="#ffffff", fg="#0b1f3a", acc="#c8f22f",
         hero='"Play like the pros. Learn with the best"', cta='"See all programs" (a search of all camps)',
         blocks=["Header: Destinations, Programs, FIP methodology, FAQs, EN / ES, cart", "Hero: video, where-and-when search", "Featured programs: city, dates, price, places left",
                 "Why us: three reasons", "Upcoming programs: four cards", "Reviews: three quotes", "Train with the FIP methodology", "Live Premier Padel experiences",
                 "Official partners: logos", "Footer: Talk to an expert (WhatsApp)"],
         notes=[(2, "good", "Every card shows city, exact dates, price and places left, so a visitor can decide without a click."),
                (1, "good", "A where-and-when search treats camps like trips, the way players already plan them."),
                (9, "good", "A WhatsApp \"Talk to an expert\" sits beside the cart for anyone who wants a person first."),
                (4, "warn", "The same four cards repeat in three sections, which pads the page.")],
         prices="Yes (camps from 330 to 950 euros)", book="Online cart, WhatsApp", proof="Three reviews, federation and tour logos", langs="EN, ES", video="Yes", cookies="None seen"),
    dict(id="bela", name="Bela Padel Center, Fernando Belasteguín's clubs", url="https://belapadelcenter.com/", who="The clubs of Fernando Belasteguín, in Barcelona, Alicante and Buenos Aires.",
         model="Personal brand, international, in person", bg="#ffffff", fg="#838383", acc="#003366",
         hero='"Centro de Pádel en Barcelona"', cta='"Reservar pista de pádel" (court booking on Playtomic)',
         blocks=["Header: Barcelona, Alicante, Buenos Aires, International, About Bela, EN / ES", "Hero: photo slider", "News: four posts", "Belasteguín's record",
                 "Our centres: three cards", "Barcelona: adult and junior academy contacts", "Alicante: camps and hotels contact", "Sponsor logos", "Funding notice", "Footer"],
         notes=[(3, "good", "Leads with numbers a visitor can check (230 titles, 16 years in a row as world number 1), not adjectives."),
                (5, "good", "Separate addresses for adult and junior academy enquiries send each person to the right coach."),
                (0, "warn", "The headline says Barcelona only, though the site serves three cities."),
                (4, "warn", "Booking goes out to Playtomic, and only for courts: there is no way to book coaching on the site.")],
         prices="No", book="Courts on Playtomic; academy by email or phone", proof="Career record, sponsor logos", langs="ES, EN", video="No", cookies="Banner"),
]

# Positioning: x 0 = local in person, 1 = global online; y 0 = personal brand, 1 = institution
POS = {"pou": (.08, .12), "bellmont": (.38, .2), "tps": (.9, .72), "m3": (.58, .9), "ppc": (.45, .68), "skool": (.86, .32), "merlo": (.3, .55),
       "hellopadel": (.94, .98), "jmb": (.16, .3), "mejora": (.5, .3), "ppa": (.42, .95), "bela": (.22, .45)}


def wireframe(s):
    W, bh, gap, top = 720, 30, 8, 14
    n = len(s["blocks"])
    H = top + n * (bh + gap) + 10
    out = [f'<svg class="wf" viewBox="0 0 {W} {H}" role="img" aria-label="Wireframe of the {s["name"]} home page, top to bottom, with what to learn from and what to avoid">',
           f'<rect x="0" y="0" width="250" height="{H}" rx="10" fill="{s["bg"]}" stroke="#8884" />']
    marked = {i: k for i, k, _ in s["notes"]}
    for i, b in enumerate(s["blocks"]):
        y = top + i * (bh + gap)
        k = marked.get(i, "")
        stroke = {"good": "#1f9d55", "warn": "#d97706"}.get(k, "none")
        fill = s["acc"] if i == 1 else "rgba(127,127,127,.22)"
        tc = s["bg"] if i == 1 else s["fg"]
        out.append(f'<rect x="12" y="{y}" width="226" height="{bh}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="{3 if k else 0}"/>')
        lab = b if len(b) <= 38 else b[:36] + "…"
        out.append(f'<text x="20" y="{y + 19}" font-size="10.5" fill="{tc}" font-family="system-ui,sans-serif">{esc(lab)}</text>')
    # callouts on the right
    notes = sorted(s["notes"], key=lambda t: t[0])
    for j, (i, k, txt) in enumerate(notes):
        by = top + i * (bh + gap) + bh / 2
        cy = 22 + j * (H - 40) / (len(notes) - 1) if len(notes) > 1 else by
        col = "#1f9d55" if k == "good" else "#d97706"
        sym = "✓" if k == "good" else "!"
        out.append(f'<path d="M240 {by} C 290 {by}, 290 {cy}, 322 {cy}" fill="none" stroke="{col}" stroke-width="2" marker-end="url(#ah-{k})"/>')
        out.append(f'<circle cx="336" cy="{cy}" r="10" fill="{col}"/><text x="336" y="{cy + 4}" font-size="12" font-weight="700" text-anchor="middle" fill="#fff" font-family="system-ui,sans-serif">{sym}</text>')
        out.append(f'<text x="352" y="{cy + 4}" font-size="11" fill="currentColor" font-family="system-ui,sans-serif">{esc(short(txt))}</text>')
    out.append("</svg>")
    return "\n".join(out)


def short(t):
    t = t.split(":")[0] if len(t.split(":")[0]) > 18 else t
    return t if len(t) <= 60 else t[:58].rsplit(" ", 1)[0] + "…"


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def chart():
    W, H, p = 640, 420, 60
    o = [f'<svg class="map" viewBox="0 0 {W} {H}" role="img" aria-label="Positioning map: from local and in person to global and online, and from personal brand to institution">',
         '<defs><marker id="ah-map" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>',
         f'<rect x="{p}" y="20" width="{W - p - 20}" height="{H - p - 20}" fill="none" stroke="currentColor" stroke-opacity=".3"/>',
         f'<line x1="{p + (W - p - 20) / 2}" y1="20" x2="{p + (W - p - 20) / 2}" y2="{H - p}" stroke="currentColor" stroke-opacity=".15" stroke-dasharray="4 4"/>',
         f'<line x1="{p}" y1="{20 + (H - p - 20) / 2}" x2="{W - 20}" y2="{20 + (H - p - 20) / 2}" stroke="currentColor" stroke-opacity=".15" stroke-dasharray="4 4"/>',
         f'<text x="{p}" y="{H - p + 22}" font-size="12" fill="currentColor">Local, in person</text>',
         f'<text x="{W - 20}" y="{H - p + 22}" font-size="12" text-anchor="end" fill="currentColor">Global, online</text>',
         f'<text x="{p - 10}" y="{H - p}" font-size="12" text-anchor="start" fill="currentColor" transform="rotate(-90 {p - 10} {H - p})">Personal brand</text>',
         f'<text x="{p - 10}" y="20" font-size="12" text-anchor="end" fill="currentColor" transform="rotate(-90 {p - 10} 20)">Institution</text>']
    X = lambda x: p + x * (W - p - 20)
    Y = lambda y: H - p - y * (H - p - 20)
    for s in SITES:
        x, y = POS[s["id"]]
        o.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="7" fill="{s["acc"]}" stroke="currentColor" stroke-width="1.5"/>')
        left = x > .7 or s["id"] == "bellmont"
        anchor = "end" if left else "start"
        dx = -12 if left else 12
        o.append(f'<text x="{X(x) + dx}" y="{Y(y) + 4}" font-size="12.5" font-weight="600" text-anchor="{anchor}" fill="currentColor">{esc(s["name"].split(",")[0])}</text>')
    # the open space
    rx, ry = X(.64), Y(.14)
    o.append(f'<ellipse cx="{rx}" cy="{ry}" rx="92" ry="44" fill="#1f9d55" fill-opacity=".14" stroke="#1f9d55" stroke-width="2" stroke-dasharray="6 4"/>')
    o.append(f'<text x="{rx}" y="{ry - 4}" font-size="13" font-weight="700" text-anchor="middle" fill="currentColor">Open space</text>')
    o.append(f'<text x="{rx}" y="{ry + 13}" font-size="11.5" text-anchor="middle" fill="currentColor">personal coach, reaching</text>')
    o.append(f'<text x="{rx}" y="{ry + 27}" font-size="11.5" text-anchor="middle" fill="currentColor">players anywhere</text>')
    o.append(f'<path d="M{X(.38) + 10} {Y(.2) + 4} L {rx - 96} {ry}" stroke="currentColor" stroke-width="1.5" fill="none" marker-end="url(#ah-map)"/>')
    o.append("</svg>")
    return "\n".join(o)


CSS = """:root{--bg:#fbfaf7;--fg:#1d1d1b;--muted:#5d5c57;--accent:#2f6b4f;--line:#e4e1d8;--card:#fff;--good:#1f7a45;--warn:#a35a00;--family-top:2rem}
@media (prefers-color-scheme:dark){:root{--bg:#141513;--fg:#ecebe6;--muted:#b0aea6;--accent:#7fc3a0;--line:#2c2d29;--card:#1c1d1a;--good:#6fd39a;--warn:#f0b45a;--family-bg:#1c1c1c;--family-fg:#b5b5b5;--family-fg-strong:#fff}}
body{background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--accent)}
main{max-width:70rem;margin:0 auto;padding:3.5rem 1.25rem 4rem}
.mark{font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:700}
h1{font-size:clamp(2rem,5.5vw,3.2rem);line-height:1.08;margin:.4rem 0 1rem;max-width:22ch}
h2{font-size:1.6rem;margin:3.5rem 0 .6rem}h3{font-size:1.25rem;margin:0}
p,li{color:var(--muted)}p strong,li strong{color:var(--fg)}
.lede{font-size:1.15rem;max-width:46rem}
.keys{display:flex;flex-wrap:wrap;gap:.5rem 1.2rem;font-size:.95rem}
.k{display:inline-flex;align-items:center;gap:.4rem}.dot{width:1rem;height:1rem;border-radius:50%;display:inline-grid;place-items:center;color:#fff;font-size:.7rem;font-weight:700}
.dg{background:#1f9d55}.dw{background:#d97706}
.toc{columns:2;gap:2rem;padding-left:1.2rem}
.lessons{display:grid;grid-template-columns:repeat(auto-fit,minmax(17rem,1fr));gap:1rem;list-style:none;padding:0;counter-reset:l}
.lessons li{background:var(--card);border:1px solid var(--line);border-left:4px solid #1f9d55;border-radius:10px;padding:1rem 1.1rem;counter-increment:l}
.lessons li::before{content:counter(l,decimal-leading-zero);display:block;font:700 .8rem ui-monospace,Menlo,monospace;color:var(--good)}
.lessons.avoid li{border-left-color:#d97706}.lessons.avoid li::before{color:var(--warn)}
.site{border-top:2px solid var(--fg);margin-top:3.5rem;padding-top:1.2rem}
.site header{display:flex;flex-wrap:wrap;align-items:baseline;gap:.3rem 1rem}
.site .model{font-size:.85rem;border:1px solid var(--line);border-radius:999px;padding:.1rem .6rem;color:var(--muted)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));gap:.3rem 1.5rem;margin:.8rem 0;font-size:.95rem}
.facts div{border-bottom:1px dashed var(--line);padding:.2rem 0}.facts b{color:var(--fg);font-weight:600}
.wf{width:100%;height:auto;max-width:56rem;display:block;margin:1rem 0;color:var(--fg)}
.notes{list-style:none;padding:0;margin:.5rem 0 0}
.notes li{padding:.35rem 0 .35rem 1.8rem;position:relative}
.notes li::before{position:absolute;left:0;top:.45rem;width:1.2rem;height:1.2rem;border-radius:50%;color:#fff;font-size:.75rem;font-weight:700;display:grid;place-items:center}
.notes .good::before{content:"\\2713";background:#1f9d55}.notes .warn::before{content:"!";background:#d97706}
.map{width:100%;max-width:46rem;height:auto;display:block;margin:1rem 0;color:var(--fg)}
.scroll{overflow-x:auto;border:1px solid var(--line);border-radius:10px}
table{border-collapse:collapse;width:100%;min-width:46rem;font-size:.92rem}
th,td{text-align:left;padding:.55rem .7rem;border-bottom:1px solid var(--line);vertical-align:top}
th{background:var(--card);color:var(--fg)}td{color:var(--muted)}td:first-child{color:var(--fg);font-weight:600}
tr.us td{background:rgba(31,157,85,.08);color:var(--fg)}
.picks{background:var(--card);border:2px dashed var(--line);border-radius:12px;padding:1.2rem 1.4rem}
footer{margin-top:4rem;padding-top:1rem;border-top:1px solid var(--line);font-size:.85rem;color:var(--muted)}
.site-links{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;margin-bottom:.8rem;font-size:.95rem}.site-links a{font-weight:600}
.top{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem 1.5rem;max-width:70rem;margin:0 auto;padding:2.2rem 1.25rem 0}
.top .name{font-weight:600;color:var(--fg);text-decoration:none}.own{display:flex;gap:1rem;margin-left:auto;font-size:.95rem}.own a{font-weight:600}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
@media (max-width:40rem){.toc{columns:1}.own{margin:0;width:100%}}"""

LEARN = [
    ("One line, one action.", "Say who Richard is, what is offered and where, then give a single next step. Marc Pou and Padel Pro Camp do this in the first screen."),
    ("Give each visitor a door.", "Split the offer into two or three paths (for example: train with Richard, bring Richard to your club, learn online). Jorge Bellmont and The Padel School both do it."),
    ("Proof that can be checked.", "Named circuits, roles and dates beat \"world class\". Bellmont lists national-team roles with years. For Richard, only what Richard agrees to publish."),
    ("Say how pricing works.", "The Padel School and Padel Skool show prices; Marc Pou at least explains the route. Even \"from\" prices or \"how we quote\" removes a barrier."),
    ("Answer questions before they are asked.", "An FAQ on level, location, languages, group size and cost (Marc Pou has eight)."),
    ("Speak the visitor's language.", "Marc Pou offers three languages. Padel lives in Spanish: Spain and Argentina, with Catalan, English and more around them."),
    ("Teach on the page.", "Not one site we read lets a visitor play a tactic step by step; some have videos, none an interactive board. Richard's plays page already does: it is the gap to own."),
    ("Put the price on the card.", "Premier Padel Academy shows city, dates, price and places left on every camp; a visitor decides without asking. JMB has prices too, but only a click deeper."),
    ("Sell time with the coach.", "JMB offers a session with its founder as its own priced line. For a personal coach, that is the whole offer: say plainly what an hour with Richard is, once Richard agrees."),
    ("Let players speak.", "Padel Pro Camp's video testimonials are the strongest proof seen; Bellmont puts quotes just above the form. Only with each player's consent."),
]
AVOID = [
    ("Paywalled or rented homes.", "Skool owns its group pages' layout and data. Richard's site stays Richard's: own files, own address."),
    ("Old news.", "A news section last updated in March 2023 tells visitors nobody is home. Fewer, dated updates are better than stale ones."),
    ("Menus that sprawl.", "Twenty-five menu items, or a discount label on every link, make a coach look like a shop."),
    ("Unbacked superlatives.", "\"Number 1 in history\" invites doubt. Plain facts persuade."),
    ("Repeated or anonymous testimonials.", "One quote under two names undoes the trust it was meant to build."),
    ("Unfinished pages.", "A main button that leads to an unfinished shop, or machine-translated buttons, costs a good coach trust. Better no button than a broken one."),
    ("Words drawn as pictures.", "Hello Padel draws its whole site on a canvas: search engines, screen readers and link previews see only its title. Richard's words stay in the page as text."),
    ("Cookie banners and trackers.", "Ten of the twelve sites ask for consent or set cookies. Richard's site needs none, and can say so."),
]


def page():
    secs = []
    for s in SITES:
        notes = "".join(f'<li class="{k}">{esc(t)}</li>' for _, k, t in sorted(s["notes"], key=lambda x: (x[1] != "good", x[0])))
        secs.append(f"""<section class="site" id="{s['id']}">
<header><h3>{esc(s['name'])}</h3><span class="model">{s['model']}</span></header>
<p>{esc(s['who'])} <a href="{s['url']}">{s['url'].replace('https://', '').rstrip('/')}</a></p>
<div class="facts"><div><b>Headline:</b> {esc(s['hero'])}</div><div><b>Main action:</b> {esc(s['cta'])}</div><div><b>Prices shown:</b> {s['prices']}</div><div><b>Booking:</b> {s['book']}</div></div>
{wireframe(s)}
<ul class="notes">{notes}</ul>
</section>""")
    rows = "".join(f"<tr><td>{esc(s['name'].split(',')[0])}</td><td>{s['prices']}</td><td>{s['book']}</td><td>{esc(s['proof'])}</td><td>{s['langs']}</td><td>{s['video']}</td><td>{s['cookies']}</td></tr>" for s in SITES)
    rows += "<tr class=\"us\"><td>Richard (proposed)</td><td>How pricing works, once agreed</td><td>One clear action, chosen by Richard</td><td>Agreed facts only; plays to try</td><td>EN, ES, CA, ES-AR, ES-MX</td><td>Plays now; films with consent</td><td>None, by design</td></tr>"
    learn = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in LEARN)
    avoid = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in AVOID)
    toc = "".join(f'<li><a href="#{s["id"]}">{esc(s["name"])}</a></li>' for s in SITES)
    defs = ('<svg width="0" height="0" aria-hidden="true" focusable="false" style="position:absolute"><defs>'
            '<marker id="ah-good" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#1f9d55"/></marker>'
            '<marker id="ah-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#d97706"/></marker></defs></svg>')
    body = f"""<body>
<a class="skip" href="#main">Skip to content</a>
{FAMILY}
<header class="top"><a class="name" href="/">Richard, padel coach</a>
<nav class="own" aria-label="This site"><a href="/admin/">How this site was made</a><a href="/designs/">Designs</a></nav></header>
<main id="main">
{defs}
<div class="mark">Research, {READ}</div>
<h1>What the best padel coaching sites do, and what Richard's can learn</h1>
<p class="lede">We read twelve of the most visible websites of padel coaches and academies close to Richard's world: former professionals, coaches of professional players, Spanish and international. For each, a drawing of its home page from top to bottom, with what to learn from <span class="k"><span class="dot dg" aria-hidden="true">&#10003;</span>(green)</span> and what to avoid <span class="k"><span class="dot dw" aria-hidden="true">!</span>(amber)</span>. Then a map of where each one sits, and what it means for Richard's site.</p>
<p>Shared openly so other coaches can learn from it too. Every observation is from each site's own public pages as read on 3 December 2026 (the first seven) and 4 December 2026 (the last five); sites change, so check before you quote. We drew each page instead of copying screenshots, so no one's photo is reproduced here. Hello Padel Academy did not load for us on 3 December; on 4 December we read it in a browser, as its text is drawn, not written.</p>
<ol class="toc">{toc}</ol>

<h2>The map</h2>
<p>Where each site sits: from a coach you meet locally to a platform you join online, and from one person's name to an institution. Most are either a local personal coach or a big online platform. The space between, a personal coach whose site reaches and teaches players anywhere, is open; Mejora tu Pádel, with remote video analysis, comes closest.</p>
{chart()}

<h2>Side by side</h2>
<div class="scroll"><table><caption class="sr">Comparison of the twelve sites and the proposal for Richard</caption>
<thead><tr><th>Site</th><th>Prices shown</th><th>How to book</th><th>Proof</th><th>Languages</th><th>Video</th><th>Cookies</th></tr></thead>
<tbody>{rows}</tbody></table></div>

<h2>Twelve sites, drawn</h2>
{''.join(secs)}

<h2>What Richard's site can take</h2>
<ol class="lessons">{learn}</ol>
<h2>What to leave out</h2>
<ol class="lessons avoid">{avoid}</ol>

<h2>Sites Richard likes</h2>
<div class="picks"><p><strong>To come.</strong> Dinis has asked Richard which websites Richard likes. When Richard answers, those sites are read the same way and added here, with what Richard likes about each.</p></div>
<p>How this was made: each site's home page was read by a research agent and measured in a browser (colours, fonts, number of images and videos, whether cookies were set). Findings and judgements are the site agent's, not the sites' own claims. <a href="/admin/">How this site was made</a>.</p>
{footer()}
</main>
</body>
</html>
"""
    return head("Padel coaching sites: what to learn", "A competitive and strategic analysis of twelve padel coaching websites, drawn and annotated, and what Richard's site can learn.", "admin/research/", CSS) + body


if __name__ == "__main__":
    write("site/admin/research/index.html", page())
