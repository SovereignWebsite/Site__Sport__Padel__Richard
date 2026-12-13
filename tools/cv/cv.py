"""Richard Brooks: a visual CV, in English and Spanish, that reads on a phone and prints to A4.

Started by cl-1.site.padel-richard@dinis on Dinis's word (13 Dec 2026, in its session): "Can you also start a project to
create a better and more professional and visual version of this CV?"
Every fact comes from Richard's own CVs (site/assets/docs/richard-brooks-cv-en.pdf and -es.pdf); each language follows its
own CV where the two differ (open with Dinis: La Cala end year, Falla's ranking, the 2018 junior, languages). Nothing added.
Run: python3 tools/cv/cv.py   (writes site/cv/index.html and site/es/cv/index.html)
PDF: node tools/cv/pdf.js     (prints both to site/assets/docs/richard-brooks-cv-2026-<lang>.pdf)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pages"))
from common import head, write  # noqa: E402

CONTACT = [("Web", "richardbrooks.es", "https://richardbrooks.es"),
           ("Instagram", "@richardbrooks_", "https://www.instagram.com/richardbrooks_/"),
           ("TikTok", "@richardbrookslife", "https://www.tiktok.com/@richardbrookslife"),
           ("Email", "richardbrooks.es@gmail.com", "mailto:richardbrooks.es@gmail.com")]

EN = dict(
    lang="en-GB", path="cv/", other=("es", "/es/cv/", "Versión en español"),
    title="Richard Brooks: CV", desc="Richard Brooks, padel and tennis coach: former ATP and World Padel Tour professional, captain of the UK padel team, Head Coach at Rocks Lane Chiswick.",
    role="Padel and tennis coach", sub="Former ATP tennis professional · Former World Padel Tour professional",
    now_h="Now",
    now=[("2026", "Head Coach", "Padel Academy, Rocks Lane Chiswick, London"),
         ("2023", "Captain, UK national padel team", "In charge of the high performance of British players")],
    stats=[("79", "Best World Padel Tour ranking"), ("27", "Best WPT pair ranking"), ("No. 1", "British padel, for many consecutive years"),
           ("91", "Best ITF Junior singles ranking"), ("1,036", "Best ATP singles ranking"), ("2×", "Second round, Junior Wimbledon")],
    profile_h="Profile",
    profile=["Richard played the ATP circuit from 1999 to 2006 after a junior career that took him twice to the second round of Junior Wimbledon. He turned to professional padel in 2013, reached the World Padel Tour main draws and the top 50 pairs in the world, and was British number 1 for many consecutive years.",
             "Since 2006 he has coached players on the ATP and WTA tours. He captains the UK national padel team and, since 2026, is Head Coach at the Padel Academy at Rocks Lane Chiswick in London."],
    coach_h="Coaching on the tours", coach_s="Ranking when Richard started, and where the player ended",
    coach=[("2007", "Jelena Janković", "SRB", "WTA", 13, 3), ("2008", "Tamira Paszek", "AUT", "WTA", 54, 36), ("2006", "Toni Holzinger", "GER", "ATP", None, 328)],
    unranked="unranked",
    short_h="Short-term work with",
    short=["Nicolás Massú, ATP 14", "Janette Husárová, WTA doubles 3", "Alejandro Falla, ATP 56", "Mariana Duque, ITF Junior 32", "Olga Savchuk, WTA 81"],
    tl_h="Career", strands=("Tennis", "Padel", "Coaching and work"),
    tl=[("1994", 0, "Wins the Alicante under-12 circuit, beating David Ferrer in the final"),
        ("1995", 0, "Runner-up, Spanish championship (Albert Costa, under-14); final against Tommy Robredo"),
        ("1996", 0, "Runner-up, UK national championship; final against Mark Hilton"),
        ("1998", 0, "Second round, Junior Wimbledon. Represents the UK at the European Junior Championship in Switzerland (won by Roger Federer). Sparring partner for Stefan Edberg at Wimbledon"),
        ("1999", 0, "Second round, Junior Wimbledon again; sparring for Stefan Edberg again. Plays the ATP circuit until 2006"),
        ("2006", 2, "Begins coaching on the ATP and WTA tours"),
        ("2010", 2, "Director and Head Coach, national centre for the province of Alicante, until 2012"),
        ("2013", 1, "Turns to professional padel on the World Padel Tour; main draws, then the top 50 pairs in the world. British number 1 for many consecutive years"),
        ("2014", 1, "Number 4 in the Valencian region; wins the year's Final Masters with Matías Nicoletti"),
        ("2015", 1, "Signs with adidas International as a player; exhibitions around the world: the Bahamas, London, France and more"),
        ("2016", 1, "Retires from professional padel; coaches pro padel players; still plays the European and World Championships for Great Britain"),
        ("2017", 2, "Works with tennis and padel players and runs his own business"),
        ("2018", 2, "Coaches one of Germany's best under-16 players to ITF Junior 30"),
        ("2019", 2, "Owner of Padel Indoor La Cala, Finestrat, until 2026"),
        ("2020", 2, "National distributor of Robin Söderling's RS brand"),
        ("2023", 2, "Captain of the UK national padel team"),
        ("2026", 2, "Head Coach, Padel Academy, Rocks Lane Chiswick, London")],
    rk_h="Rankings", rk_t="Tennis", rk_p="Padel",
    rk_tennis=[("ATP singles", "1,036"), ("ATP doubles", "586"), ("ITF Junior singles", "91"), ("ITF Junior doubles", "82"), ("ITF Seniors +35", "111")],
    rk_padel=[("World Padel Tour", "79"), ("World Padel Tour, pair", "27"), ("British Padel Tour", "1"), ("Spanish Federation", "12"), ("Valencian region", "4"), ("Alicante province", "1")],
    cred_h="Qualifications",
    cred=["Tennis professional registration, Pro 7352 (RPT 1381)", "RPT Professional 1 (58032)", "Padel professional registration, Pro 10610"],
    edu_h="Education", edu=["E.G.B., Sierra Helada, Benidorm", "GCSE, high school, UK", "Study module in tourism, UK"],
    lang_h="Languages", langs=["Spanish", "English", "French"],
    contact_h="Contact",
    credit="Photos: Richard Brooks. Facts from Richard's own CV. Designed for Richard's site.",
    print_btn="Print or save as PDF", pdf="Download PDF",
    draft="Draft for Richard and Dinis: not yet linked from the site.",
)

ES = dict(
    lang="es-ES", path="es/cv/", other=("en", "/cv/", "English version"),
    title="Richard Brooks: currículum", desc="Richard Brooks, entrenador de pádel y tenis: ex profesional de la ATP y del World Padel Tour, capitán de la selección británica de pádel, Head Coach en Rocks Lane Chiswick.",
    role="Entrenador de pádel y tenis", sub="Ex jugador profesional de tenis ATP · Ex jugador profesional del World Padel Tour",
    now_h="Ahora",
    now=[("2026", "Head Coach Manager", "Academia de pádel del club Rocks Lane Chiswick, Londres"),
         ("2023", "Capitán de la selección del Reino Unido de pádel", "Encargado del alto rendimiento de los jugadores británicos")],
    stats=[("79", "Mejor ranking World Padel Tour"), ("27", "Mejor ranking de pareja WPT"), ("Nº 1", "Británico, durante muchos años consecutivos"),
           ("91", "Mejor ranking ITF Junior individual"), ("1.036", "Mejor ranking ATP individual"), ("2×", "Segunda ronda de Wimbledon Junior")],
    profile_h="Perfil",
    profile=["Richard jugó el circuito profesional de la ATP de 1999 a 2006, tras una etapa júnior en la que llegó dos veces a la segunda ronda del cuadro principal de Wimbledon Junior. En 2013 se dedicó al pádel profesional en el World Padel Tour, donde entró entre las 50 mejores parejas del mundo, y fue número 1 británico durante muchos años consecutivos.",
             "Desde 2006 entrena a jugadores y jugadoras de los circuitos ATP y WTA. Es capitán de la selección del Reino Unido de pádel y, desde 2026, Head Coach Manager de la academia de pádel del club Rocks Lane Chiswick, en Londres."],
    coach_h="Entrenador en los circuitos", coach_s="Ranking al empezar con Richard y puesto al que llegó",
    coach=[("2007", "Jelena Janković", "SRB", "WTA", 13, 3), ("2008", "Tamira Paszek", "AUT", "WTA", 54, 36), ("2006", "Toni Holzinger", "GER", "ATP", None, 328)],
    unranked="sin ranking",
    short_h="También, por semanas, con",
    short=["Nicolás Massú, nº 14 ATP", "Janette Husárová, nº 3 WTA dobles", "Alejandro Falla, nº 54 ATP", "Mariana Duque, nº 32 Junior ITF y nº 66 WTA", "Olga Savchuk, nº 81 WTA"],
    tl_h="Trayectoria", strands=("Tenis", "Pádel", "Entrenador y empresa"),
    tl=[("1994", 0, "Campeón del circuito alicantino, categoría alevín, venciendo en la final a David Ferrer"),
        ("1995", 0, "Subcampeón de España, torneo Albert Costa, categoría infantil; final contra Tommy Robredo"),
        ("1996", 0, "Subcampeón del campeonato del Reino Unido; final contra Mark Hilton"),
        ("1998", 0, "Segunda ronda del cuadro principal de Wimbledon Junior. Representa al Reino Unido en el Campeonato de Europa Junior en Suiza (ganador: Roger Federer). Sparring de Stefan Edberg en Wimbledon"),
        ("1999", 0, "Otra vez segunda ronda de Wimbledon Junior; de nuevo sparring de Stefan Edberg. Juega el circuito ATP hasta 2006"),
        ("2006", 2, "Empieza a entrenar a jugadores de los circuitos ATP y WTA"),
        ("2010", 2, "Director del Centro de Tecnificación de tenis de Alicante, Federación de la Comunidad Valenciana, hasta 2012"),
        ("2013", 1, "Se dedica al pádel profesional en el World Padel Tour y entra entre las 50 mejores parejas del mundo. Número 1 británico durante muchos años consecutivos"),
        ("2014", 1, "Número 4 de la Comunidad Valenciana; gana el Máster final del año con Matías Nicoletti"),
        ("2015", 1, "Ficha por adidas Internacional como jugador; exhibiciones por el mundo: Bahamas, Londres, Francia, Dubái, Arabia Saudí, Portugal y muchos más"),
        ("2016", 1, "Se retira del pádel profesional y entrena a jugadores profesionales; sigue compitiendo en Europeos y Mundiales con Gran Bretaña"),
        ("2017", 2, "Trabaja con jugadores de tenis y pádel y gestiona sus propios negocios"),
        ("2018", 2, "Lleva a uno de los mejores jugadores júnior de Alemania, sin ranking, al top 50 mundial ITF Junior"),
        ("2019", 2, "Propietario de Padel Indoor La Cala, Finestrat, hasta 2025"),
        ("2020", 2, "Distribuidor nacional de la marca RS de Robin Söderling"),
        ("2023", 2, "Capitán de la selección del Reino Unido de pádel"),
        ("2026", 2, "Head Coach Manager, academia de pádel del club Rocks Lane Chiswick, Londres")],
    rk_h="Rankings", rk_t="Tenis", rk_p="Pádel",
    rk_tennis=[("ATP individual", "1.036"), ("ATP dobles", "586"), ("ITF Junior individual", "91"), ("ITF Junior dobles", "82"), ("ITF veteranos", "111")],
    rk_padel=[("World Padel Tour", "79"), ("World Padel Tour, pareja", "27"), ("Circuito británico", "1"), ("Federación Española", "12"), ("Federación C. Valenciana", "4"), ("Federación Alicantina", "1")],
    cred_h="Titulaciones",
    cred=["Registro profesional de tenis, Pro nº 7352 (RPT 1381)", "RPT Professional 1 (nº 58032)", "Registro profesional de pádel, Pro nº 10610"],
    edu_h="Formación", edu=["E.G.B., Sierra Helada, Benidorm", "GCSE, bachillerato en Inglaterra", "Módulo de turismo, Inglaterra"],
    lang_h="Idiomas", langs=["Español", "Inglés", "Francés", "Portugués", "Italiano"],
    contact_h="Contacto",
    credit="Fotos: Richard Brooks. Datos del currículum de Richard. Diseñado para la web de Richard.",
    print_btn="Imprimir o guardar en PDF", pdf="Descargar PDF",
    draft="Borrador para Richard y Dinis: aún no enlazado desde la web.",
)

NAVY, CREAM, GOLD = "#002439", "#ECDFAF", "#C9A85A"
STRAND_C = ["#7FB2D9", "#E3C66B", "#E9E4D4"]

CSS = """@import url(/assets/fonts/fonts.css);
:root{--navy:#002439;--navy2:#03304b;--cream:#ECDFAF;--gold:#D9BC6A;--ink:#0d1b24;--paper:#fbf8ef;--muted:#5b6670;--line:#d9d1b8;--t:#2f6f9f;--p:#a8841f;--w:#55606a}
*{box-sizing:border-box}
html{background:#d8d4c8}
body{margin:0;font-family:Inter,system-ui,sans-serif;color:var(--ink);background:#d8d4c8;line-height:1.5}
.tools{max-width:210mm;margin:1rem auto;padding:0 1rem;display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;justify-content:space-between;font-size:1rem}
.tools a,.tools button{font:600 1rem Inter,sans-serif;color:var(--navy);background:var(--cream);border:1px solid var(--navy);border-radius:999px;padding:.55rem 1.1rem;text-decoration:none;cursor:pointer;min-height:44px}
.tools .note{color:#3b3b3b;flex-basis:100%}
.sheet{max-width:210mm;margin:0 auto 1.5rem;background:var(--paper);box-shadow:0 6px 30px rgba(0,0,0,.18);overflow:hidden}
.serif{font-family:"Cormorant Garamond",Georgia,serif}
.top{background:var(--navy);color:var(--cream);display:grid;grid-template-columns:1fr;position:relative}
.top .ph{position:relative;min-height:15rem;overflow:hidden}
.top .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:30% 30%}
.top .ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,36,57,0) 40%,var(--navy) 100%)}
.top .id{padding:1.4rem 1.4rem 1.6rem;position:relative}
.top .lock{width:min(70vw,17rem);height:auto;display:block}
.top .role{font:600 1rem Inter,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);margin:1rem 0 .2rem}
.top .sub{margin:0;color:#e9e3cf;font-size:1rem}
.now{display:grid;gap:.7rem;margin-top:1.2rem}
.now div{border:1px solid rgba(236,223,175,.35);border-left:3px solid var(--gold);padding:.6rem .8rem;background:rgba(255,255,255,.04)}
.now b{display:block;color:#fff;font-size:1.05rem}.now span{color:#d7d0b8;font-size:1rem}.now i{font-style:normal;color:var(--gold);font-weight:700;margin-right:.4rem}
.body{padding:1.4rem}
h2{font-family:"Cormorant Garamond",Georgia,serif;font-weight:600;color:var(--navy);font-size:1.9rem;line-height:1.1;margin:1.6rem 0 .8rem;display:flex;align-items:center;gap:.7rem}
h2::after{content:"";flex:1;height:1px;background:var(--line)}
h2:first-child{margin-top:0}
.stats{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:.6rem}
.stats li{background:#fff;border:1px solid var(--line);border-top:3px solid var(--navy);padding:.7rem .8rem}
.stats b{display:block;font-family:"Cormorant Garamond",Georgia,serif;font-size:2.4rem;line-height:1;color:var(--navy)}
.stats span{font-size:1rem;color:var(--muted)}
.prof p{margin:0 0 .7rem;font-size:1.05rem}
.coach{list-style:none;margin:0;padding:0;display:grid;gap:.7rem}
.coach li{display:grid;grid-template-columns:1fr;gap:.3rem;background:#fff;border:1px solid var(--line);padding:.7rem .8rem}
.coach .who b{font-size:1.05rem;color:var(--navy)}.coach .who span{color:var(--muted);font-size:1rem;margin-left:.35rem}
.coach li{grid-template-columns:1fr auto;align-items:center}
.jump{margin:0;display:flex;align-items:baseline;gap:.5rem;white-space:nowrap}.jump .from{color:var(--muted);font-weight:600}.jump .arr{color:var(--gold);font-weight:700}.jump b{font-family:"Cormorant Garamond",Georgia,serif;font-size:1.7rem;line-height:1;color:var(--navy)}
.coach .cap{font-size:1rem;color:var(--muted)}
.short{margin:.6rem 0 0;font-size:1rem;color:var(--muted)}.short b{color:var(--ink)}
.legend{display:flex;flex-wrap:wrap;gap:.4rem 1rem;margin:0 0 .6rem;padding:0;list-style:none;font-size:1rem}
.legend li::before{content:"";display:inline-block;width:.8rem;height:.8rem;border-radius:50%;margin-right:.35rem;vertical-align:-.05rem;background:var(--c)}
.tl{list-style:none;margin:0;padding:0 0 0 1.2rem;border-left:2px solid var(--line)}
.tl li{position:relative;padding:0 0 .7rem .4rem;font-size:1rem}
.tl li::before{content:"";position:absolute;left:-1.62rem;top:.3rem;width:.8rem;height:.8rem;border-radius:50%;background:var(--c);border:2px solid var(--paper)}
.tl b{font-family:"Cormorant Garamond",Georgia,serif;font-size:1.3rem;color:var(--navy);margin-right:.45rem}
.s0{--c:var(--t)}.s1{--c:var(--p)}.s2{--c:var(--w)}
.cols{display:grid;gap:1rem}
table{width:100%;border-collapse:collapse;font-size:1rem;background:#fff;border:1px solid var(--line)}
caption{text-align:left;font-weight:700;color:var(--navy);padding:.3rem 0;font-size:1rem}
td{padding:.35rem .6rem;border-top:1px solid #eee7d3}td:last-child{text-align:right;font-weight:700;color:var(--navy);font-variant-numeric:tabular-nums}
.facts ul{margin:0;padding:0 0 0 1.1rem;font-size:1rem}.facts h3{font:700 1rem Inter,sans-serif;color:var(--navy);text-transform:uppercase;letter-spacing:.12em;margin:0 0 .4rem}
.contact{list-style:none;margin:0;padding:0;font-size:1rem}.contact li{padding:.15rem 0}.contact span{display:block;color:var(--muted);font-size:.9em}.langs{margin:0}.contact a{color:var(--navy);font-weight:600}
.band{background:var(--navy);color:var(--cream);display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.6rem;padding:.8rem 1.4rem;font-size:1rem}
.band img{height:2.2rem;width:auto}
.strip{display:grid;grid-template-columns:repeat(3,1fr);gap:0}.strip img{width:100%;height:9rem;object-fit:cover;display:block}
@media (min-width:46rem){
 .top{grid-template-columns:1.05fr 1fr}.top .ph{min-height:100%}.top .ph::after{background:linear-gradient(90deg,rgba(0,36,57,0) 55%,var(--navy) 100%)}
 .top .id{padding:2rem 2rem 2rem 1.2rem}
 .stats{grid-template-columns:repeat(3,1fr)}
 .body{padding:1.8rem 2rem}
 .two{display:grid;grid-template-columns:1.1fr 1fr;gap:1.8rem}
 .cols{grid-template-columns:1fr 1fr}
 .facts{display:grid;grid-template-columns:repeat(3,1fr);gap:1.2rem}
}
@media print{
 @page{size:A4;margin:0}
 html,body{background:#fff}
 body{-webkit-print-color-adjust:exact;print-color-adjust:exact;font-size:9pt}
 .tools{display:none}
 .sheet{box-shadow:none;margin:0;max-width:none;width:210mm;height:297mm;page-break-after:always;break-after:page;display:flex;flex-direction:column}
 .sheet:last-of-type{page-break-after:auto;break-after:auto}
 .top{grid-template-columns:1.05fr 1fr}.top .ph{min-height:100%}.top .ph::after{background:linear-gradient(90deg,rgba(0,36,57,0) 55%,var(--navy) 100%)}
 .top .id{padding:9mm 10mm 9mm 4mm}.top .lock{width:62mm}
 .top .role{font-size:9pt;margin-top:5mm}.top .sub{font-size:8.5pt}
 .now{gap:2.5mm;margin-top:5mm}.now div{padding:2mm 3mm}.now b{font-size:10pt}.now span{font-size:8.5pt}
 .body{padding:7mm 10mm;flex:1}
 h2{font-size:17pt;margin:5mm 0 3mm}
 .stats{grid-template-columns:repeat(3,1fr);gap:2.5mm}.stats li{padding:2.5mm 3mm}.stats b{font-size:22pt}.stats span{font-size:8pt}
 .prof p{font-size:9.5pt;margin-bottom:2mm}
 .two{display:grid;grid-template-columns:1.1fr 1fr;gap:7mm}
 .coach{gap:2.5mm}.coach li{padding:2.5mm 3mm;gap:1mm}.coach .who b{font-size:10pt}.coach .who span,.coach .cap{font-size:8pt}
 .jump .from{font-size:8.5pt}.jump b{font-size:15pt}
 .short{font-size:8.5pt}
 .legend{font-size:8.5pt;margin-bottom:2mm}
 .tl{padding-left:4.5mm}.tl li{font-size:8.6pt;padding:0 0 1.9mm 1.5mm}.tl li::before{left:-6.2mm;top:1mm;width:3mm;height:3mm}.tl b{font-size:11pt}
 .cols{grid-template-columns:1fr 1fr;gap:4mm}
 table,caption,.facts ul,.contact{font-size:8.5pt}td{padding:1mm 2.5mm}
 .facts{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm}.facts h3{font-size:8pt}
 .band{font-size:8pt;padding:3mm 10mm}.band img{height:8mm}
 .strip img{height:38mm}
 a{text-decoration:none}
}"""


def coach_row(year, name, cc, tour, a, b, w):
    a_lab = w["unranked"] if a is None else f"{tour} {a}"
    return (f'<li><div class="who"><b>{name}</b><span>{cc} · {year}</span></div>'
            f'<p class="jump"><span class="from">{a_lab}</span><span class="arr" aria-hidden="true">→</span><b>{tour} {b}</b></p></li>')


def page(w):
    o_code, o_href, o_lab = w["other"]
    pdf = f"/assets/docs/richard-brooks-cv-2026-{'en' if w['lang'].startswith('en') else 'es'}.pdf"
    now = "".join(f"<div><b><i>{y}</i>{t}</b><span>{d}</span></div>" for y, t, d in w["now"])
    stats = "".join(f"<li><b>{n}</b><span>{x}</span></li>" for n, x in w["stats"])
    prof = "".join(f"<p>{p}</p>" for p in w["profile"])
    coach = "".join(coach_row(*c, w) for c in w["coach"])
    short = f'<p class="short"><b>{w["short_h"]}:</b> {"; ".join(w["short"])}.</p>'
    legend = "".join(f'<li class="s{i}">{s}</li>' for i, s in enumerate(w["strands"]))
    tl = "".join(f'<li class="s{s}"><b>{y}</b>{t}</li>' for y, s, t in w["tl"])
    rows = lambda rs: "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rs)
    ul = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    contact = "".join(f'<li><span>{k}</span><a href="{u}">{v}</a></li>' for k, v, u in CONTACT)
    body = f"""<body>
<nav class="tools" aria-label="{w['title']}"><a href="{o_href}" hreflang="{o_code}">{o_lab}</a><a href="{pdf}" type="application/pdf">{w['pdf']}</a><p class="note">{w['draft']}</p></nav>
<main>
<article class="sheet" aria-label="{w['title']}, 1">
<header class="top">
<div class="ph"><img src="/assets/photos/gallery/richard-01.webp" width="1200" height="800" alt="Richard Brooks with a padel racket"></div>
<div class="id"><h1 style="margin:0"><img class="lock" src="/assets/brand/rb-wordmark-cream.svg" alt="Richard Brooks" width="407" height="227"></h1>
<p class="role">{w['role']}</p><p class="sub">{w['sub']}</p>
<div class="now" role="group" aria-label="{w['now_h']}">{now}</div></div>
</header>
<div class="body">
<ul class="stats">{stats}</ul>
<div class="two">
<section><h2>{w['profile_h']}</h2><div class="prof">{prof}</div></section>
<section><h2>{w['coach_h']}</h2><ul class="coach">{coach}</ul><p class="short">{w['coach_s']}.</p>{short}</section>
</div>
</div>
<div class="strip"><img src="/assets/photos/gallery/richard-15.webp" width="845" height="1200" alt="Richard Brooks playing tennis" loading="lazy"><img src="/assets/photos/gallery/richard-05.webp" width="1200" height="800" alt="Richard Brooks playing padel" loading="lazy"><img src="/assets/photos/gallery/richard-17.webp" width="720" height="478" alt="Richard Brooks at the International Padel Challenge, Lisbon 2012" loading="lazy"></div>
</article>
<article class="sheet" aria-label="{w['title']}, 2">
<div class="body">
<section><h2>{w['tl_h']}</h2><ul class="legend">{legend}</ul><ol class="tl">{tl}</ol></section>
<section><h2>{w['rk_h']}</h2><div class="cols"><table><caption>{w['rk_t']}</caption>{rows(w['rk_tennis'])}</table><table><caption>{w['rk_p']}</caption>{rows(w['rk_padel'])}</table></div></section>
<section class="facts" aria-label="{w['cred_h']}" style="margin-top:1.2rem"><div><h3>{w['cred_h']}</h3>{ul(w['cred'])}</div><div><h3>{w['edu_h']}</h3>{ul(w['edu'])}<h3 style="margin-top:.8rem">{w['lang_h']}</h3><p class="langs">{", ".join(w['langs'])}</p></div><div><h3>{w['contact_h']}</h3><ul class="contact">{contact}</ul></div></section>
</div>
<footer class="band"><img src="/assets/brand/rb-monogram-cream.svg" alt="" width="358" height="291"><span>{w['credit']}</span><span>#RICHARDBROOKSLIFE</span></footer>
</article>
</main>
</body>
</html>
"""
    alts = [("en-GB", "cv/"), ("es-ES", "es/cv/")]
    return head(w["title"], w["desc"], w["path"], CSS, lang=w["lang"], noindex=True, alternates=alts,
                site_name="Richard Brooks", image_alt="Richard Brooks") + body


if __name__ == "__main__":
    for w in (EN, ES):
        write(f"site/{w['path']}index.html", page(w))
