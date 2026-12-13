#!/usr/bin/env python3
"""Generate site/designs/: five design previews, each built on a different idea, each in five languages.
Run from the repository root: python3 tools/pages/designs.py
Placeholder words only (tools/pages/i18n.py): no facts about Richard, no photos or likeness, no web fonts."""
import sys, os, shutil
sys.path.insert(0, os.path.dirname(__file__))
from common import head, footer, FAMILY, write, U
from i18n import LANGS, T
import vault

EMBED = '<script src="https://padel.sport.sovereignweb.site/studio/embed.js" defer></script>'
SKIP = {"en": "Skip to content", "es": "Saltar al contenido", "ca": "Salta al contingut", "es-ar": "Saltar al contenido", "es-mx": "Saltar al contenido"}
SLUGS = ["pro", "board", "passport", "draw", "ticket"]  # picker order: The Pro first (Dinis, 4 Dec: keep 1, 2, 4 and 5; Scouting Report removed)
NIX = {"board": 0, "passport": 1, "scouting": 2, "draw": 3, "ticket": 4, "pro": 5}  # index into T[lang]["names"] and ["ideas"]
BASE_CSS = """footer a,main a{overflow-wrap:anywhere}
.preview{font:.78rem/1.3 system-ui,sans-serif;padding:.25rem 11rem .25rem .8rem;display:flex;gap:.45rem;align-items:center;justify-content:flex-end;position:relative;min-height:2.1rem;z-index:35}
.preview p{margin:0}.dtag{font-weight:500;letter-spacing:.12em;text-transform:uppercase;font-size:.68rem}
.preview .picker summary{min-height:26px;padding:0 .55rem;border-width:1px;font-weight:500;font-size:.78rem;gap:.25rem}.preview .picker summary::after{width:.3rem;height:.3rem;border-width:0 1px 1px 0}.preview .flags{margin-right:.25rem}.preview .flag{width:18px;height:12px}
.langpick summary{white-space:nowrap}
.flags{display:inline-flex;gap:.2rem;margin-right:.35rem;vertical-align:middle}.flag{display:block;width:21px;height:14px;border-radius:2px;box-shadow:0 0 0 1px rgba(127,127,127,.35)}
.plangs .flags{margin-right:.45rem}
.picker.dpick .panel{max-height:calc(100vh - 5rem);overflow:auto}
.ptitle{max-width:64rem;margin:0 auto .8rem!important;font:1rem/1.5 system-ui,sans-serif}
.sws-top{position:absolute!important;top:0;left:0;z-index:36;border:0!important;padding:0 .8rem!important;height:2.1rem;align-items:center;gap:.6rem!important;font-size:.72rem!important;background:transparent}
.family-credit{top:.3rem!important}
.preview{justify-content:space-between;padding-left:7.5rem}.preview .langpick{order:1}.preview .dtag{order:2}.preview .dpick{order:3}
@media (min-width:40.01rem){.preview .dtag{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%)}}
@media (max-width:40rem){.preview{justify-content:space-between;flex-wrap:nowrap;padding:2.1rem .8rem .3rem}.dpick .fl{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
[data-padel-play] .stage.has-toggle{display:flex;flex-direction:column;padding-top:0!important}[data-padel-play] .stage-toggle{position:static!important;inset:auto!important;align-self:flex-start;margin:.5rem 0 0!important}
.picker summary{cursor:pointer;font-weight:700;list-style:none;display:inline-flex;align-items:center;gap:.35rem;min-height:44px;padding:0 .8rem;border:2px solid currentColor;border-radius:999px}
.picker summary::-webkit-details-marker{display:none}.picker summary::after{content:"";width:.4rem;height:.4rem;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg) translateY(-2px)}
.picker .panel{position:absolute;left:0;right:0;top:100%;z-index:40;background:#fff;color:#1d1d1b;padding:1rem;box-shadow:0 12px 30px rgba(0,0,0,.3);text-align:left}
.picker .panel a{color:#1d1d1b}
.pcards{list-style:none;margin:0 auto;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:.8rem;max-width:64rem}
.pcards a{display:block;text-decoration:none;border:2px solid #ddd;border-radius:8px;overflow:hidden;font-weight:700}
.pcards a[aria-current]{border:3px solid #c2410c;outline:3px solid #c2410c;outline-offset:2px}
.pcards a[aria-current] span::after{content:" \\2713"}
.pcards img{display:block;width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;object-position:top}.pcards span{display:block;padding:.4rem .5rem}
.picker .panel p{max-width:64rem;margin:.8rem auto 0}
.plangs{list-style:none;margin:0 auto;padding:0;display:flex;flex-wrap:wrap;gap:.4rem 1.4rem;justify-content:center}
.plangs a{display:inline-block;padding:.5rem .2rem}.plangs a[aria-current]{font-weight:700;text-decoration:none}
@media (max-width:52rem){.pcards{grid-template-columns:1fr 1fr}}
.site-links{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;margin-bottom:.8rem;font-size:.95rem}.site-links a{font-weight:600}
.vid{margin:3rem 0 1rem;max-width:60rem}.prow{display:grid;grid-template-columns:1fr 1.4fr;gap:1rem;margin-bottom:1.2rem;align-items:start}.prow figure{margin:0}.prow img{display:block;width:100%;height:auto;border-radius:10px}.prow figcaption{margin-top:.4rem}.prow figcaption a{color:inherit}.prow q{font-style:italic;font-weight:700}@media (max-width:40rem){.prow{grid-template-columns:1fr}}.vid h2{margin:0 0 .8rem}.vgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:1.2rem;align-items:start}.vgrid figure{margin:0;min-width:0}.vgrid figcaption{margin-top:.4rem}.vgrid figcaption a{color:inherit}.vgrid video,.vgrid img{display:block;width:100%;height:auto;border-radius:10px}
.vitem{margin:0}.vitem figcaption{margin-top:.4rem}.vplay{margin-top:.6rem;font:700 1rem system-ui,sans-serif;min-height:44px;padding:.4rem 1rem;border-radius:999px;border:2px solid currentColor;background:transparent;color:inherit;cursor:pointer}
.more-plays{margin:.6rem 0 0;font:700 1rem system-ui,sans-serif}.vstatus,.vcredit{margin:.5rem 0 0}.vcredit a{color:inherit}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}"""


HOME = "pro"  # Richard chose the look of his old site (Dinis, 4 Dec 2026, keeper gen 3's session)


def path(slug, lang, home=False):
    if home:
        return dict((c, p) for c, _, p, _ in LANGS)[lang]
    lp = dict((c, p) for c, _, p, _ in LANGS)[lang]
    return f"designs/{slug}/{lp}" if slug else f"designs/{lp}"


def hl(lang):
    return dict((c, h) for c, h, _, _ in LANGS)[lang]



# Small inline flags for the language picker (Dinis, 5 Dec: "a flag for the country and a flag for the culture").
# Country first, then the culture's own flag where it differs (Catalan: the senyera). Simplified, decorative only.
def _f(inner):
    return f'<svg class="flag" viewBox="0 0 30 20" width="21" height="14" aria-hidden="true" focusable="false">{inner}</svg>'
FLAG = {
    "gb": _f('<rect width="30" height="20" fill="#012169"/><path d="M0 0L30 20M30 0L0 20" stroke="#fff" stroke-width="4"/><path d="M0 0L30 20M30 0L0 20" stroke="#C8102E" stroke-width="1.6"/><path d="M15 0V20M0 10H30" stroke="#fff" stroke-width="6"/><path d="M15 0V20M0 10H30" stroke="#C8102E" stroke-width="3.4"/>'),
    "es": _f('<rect width="30" height="20" fill="#AA151B"/><rect y="5" width="30" height="10" fill="#F1BF00"/>'),
    "cat": _f('<rect width="30" height="20" fill="#FCDD09"/><path d="M0 3.3H30M0 7.8H30M0 12.2H30M0 16.7H30" stroke="#DA121A" stroke-width="2.2"/>'),
    "ar": _f('<rect width="30" height="20" fill="#74ACDF"/><rect y="6.67" width="30" height="6.67" fill="#fff"/><circle cx="15" cy="10" r="2" fill="#F6B40E"/>'),
    "mx": _f('<rect width="30" height="20" fill="#fff"/><rect width="10" height="20" fill="#006847"/><rect x="20" width="10" height="20" fill="#CE1126"/><circle cx="15" cy="10" r="2.3" fill="#8C5A2B"/>'),
}
FLAGS = {"en": ["gb"], "es": ["es"], "ca": ["es", "cat"], "es-ar": ["ar"], "es-mx": ["mx"]}
def flags(c):
    return '<span class="flags">' + "".join(FLAG[k] for k in FLAGS[c]) + '</span>'

def preview(t, slug, lang, home=False, sub=""):
    cur = slug if slug else None
    cards = "".join(
        f'<li><a href="/{path(d, lang, home and d == HOME)}"{" aria-current=\"page\"" if d == cur else ""}>'
        f'<img src="/assets/designs/{d}-{lang}.jpg" width="960" height="600" alt="" loading="lazy" decoding="async"><span>{i + 1}. {t["names"][NIX[d]]}</span></a></li>'
        for i, d in enumerate(SLUGS))
    links = "".join(f'<li><a href="/{path(slug, c, home)}{sub}" hreflang="{h}" lang="{h}"{" aria-current=\"page\"" if c == lang else ""}>{flags(c)}{n}</a></li>' for c, h, _, n in LANGS)
    cur_name = dict((c, n) for c, _, _, n in LANGS)[lang]
    # One compact bar (draft tag, language), and the five designs on a floating button that stays on screen
    # (Dinis via b.padel.studio, 4 Dec: "If you just show them one design, they think that's it"; dima.b's 5-designs button).
    return (f'<aside class="preview" aria-label="{t["compare"]}"><p class="dtag" title="{t["draft_short"]}"><span aria-hidden="true">{t["draft_tag"]}</span><span class="sr">{t["draft_short"]}</span></p>'
            f'<details class="picker langpick"><summary><span class="sr">{t["lang"]}: {cur_name}</span>{flags(lang)}<span aria-hidden="true">{lang.upper()}</span></summary><div class="panel"><ul class="plangs">{links}</ul></div></details>'
            f'<details class="picker dpick"><summary><span class="fl">{t["choose"]} · </span>{len(SLUGS)}</summary><div class="panel"><p class="ptitle"><b>{t["choose"]}.</b> {t["ix_pick"]} {t["draft_short"]}</p><ul class="pcards">{cards}</ul>'
            f'<p><a href="/{path("", lang)}">{t["all_five"]}</a></p></div></details></aside>')


def alts(slug, home=False):
    return [(h, path(slug, c, home)) for c, h, _, _ in LANGS]


def lede(x):
    """design.b round 2: no "This design is a..." framing; keep what follows the colon."""
    x = x.split(": ", 1)[1] if ": " in x else x
    return x[0].upper() + x[1:]


IG = "https://www.instagram.com/richardbrooks_/"


def photo(t, cls, kind="profile", eager=True):
    """Richard's photo (consent: Dinis posted it in richard.b's session, 4 Dec 2026; see docs/keeper/media.md), with its credit."""
    alt = "Richard, " + t["coach"][0].lower() + t["coach"][1:]
    load = "eager" if eager else "lazy"
    if kind == "portrait":
        img = f'<img src="/assets/photos/richard-portrait-450x600.webp" width="450" height="600" alt="{alt}" loading="{load}" decoding="async">'
    else:
        img = (f'<img src="/assets/photos/richard-profile-800.webp" srcset="/assets/photos/richard-profile-400.webp 400w, /assets/photos/richard-profile-800.webp 800w" '
               f'sizes="(max-width: 40rem) 60vw, 22rem" width="800" height="800" alt="{alt}" loading="{load}" decoding="async">')
    return f'<figure class="{cls}">{img}<figcaption><a href="{IG}">{t["photo_credit"]}</a></figcaption></figure>'


QUOTE = {"en": "Focus on where you want to go, not on what you fear."}
QUOTE_ES = "Céntrate hacia donde quieres ir, no en lo que temes."


def photos_row(t):
    """Two of Richard's Instagram photos (posted by Dinis in richard.b's session, 4 Dec 2026), the crowd blurred."""
    lang_en = t["coach"] == "Padel coach"
    q = QUOTE["en"] if lang_en else QUOTE_ES
    alt = "Richard"
    return (f'<div class="prow"><figure><img src="/assets/photos/richard-dubai-2022.webp" width="1200" height="1188" alt="{alt}, World Padel Championships, Dubai 2022" loading="lazy" decoding="async">'
            f'<figcaption>World Padel Championships, Dubai 2022. <a href="{IG}">{t["photo_credit"]}</a></figcaption></figure>'
            f'<figure><img src="/assets/photos/richard-wpt-madrid.webp" width="1200" height="680" alt="{alt}, World Padel Tour, Madrid" loading="lazy" decoding="async">'
            f'<figcaption><q>{q}</q> World Padel Tour, Madrid. <a href="{IG}">{t["photo_credit"]}</a></figcaption></figure></div>')


def video_block(t):
    """The cleared videos, decrypted in the browser from the public media vault (site/assets/vault-media.js)."""
    return (f'<section class="vid" aria-label="{t["video_t"]}" data-vault-server="{vault.SERVER}" data-vault-id="{vault.VAULT_ID}" '
            f'data-vault-read-key="{vault.READ_KEY}" data-vault-refs="{vault.REFS}"><h2>{t["video_t"]}</h2>'
            f'{photos_row(t)}<div class="vgrid"></div><p class="vstatus" role="status">{t["video_open"]}</p>'
            f'<p class="vcredit">{t["video_credit"]}</p></section>')


def play(theme, pid="serve-and-move-in", more=None):
    """One animated play; with more=(t, slug, lang, home) it links to that design's own Plays page (a chosen design stays chosen)."""
    link = ""
    if more:
        t, slug, lang, home = more
        link = f'<p class="more-plays"><a href="/{path(slug, lang, home)}plays/">{t["more_plays"]}</a></p>'
    return f'<div data-padel-play="{pid}" data-theme="{theme}" data-view="top"></div>{link}'


def page(slug, lang, title, desc, css, body, home=False, sub=""):
    t = T[lang]
    card = f"{U}assets/share/design-{slug}.jpg" if os.path.exists(f"site/assets/share/design-{slug}.jpg") else None
    return (head(title, desc, path(slug, lang, home) + sub, BASE_CSS + "\n" + css, lang=hl(lang), alternates=[(h, x + sub) for h, x in alts(slug, home)], image=card, image_alt=f"Design preview: {title}")
            + f'<body class="d-{slug}">\n<a class="skip" href="#main">{SKIP[lang]}</a>\n{FAMILY}\n{preview(t, slug, lang, home, sub)}\n{body}\n{EMBED}\n<script src=\"/assets/vault-media.js\" defer></script>\n</body>\n</html>\n')


def court_svg(cls, label):
    return (f'<svg class="{cls}" viewBox="-4 -4 208 108" role="img" aria-label="{label}"><rect width="200" height="100" class="cs"/>'
            '<g class="cl"><rect width="200" height="100"/><line x1="30.5" y1="0" x2="30.5" y2="100"/><line x1="169.5" y1="0" x2="169.5" y2="100"/>'
            '<line x1="30.5" y1="50" x2="169.5" y2="50"/></g><line x1="100" y1="-3" x2="100" y2="103" class="cn"/></svg>')


# ------------------------------------------------------------------ 1. Tactics board: the method leads
BOARD_CSS = """:root{--bg:#20362c;--fg:#f6f3ea;--muted:#ebeee5;--chalk:#f4d56a;--line:rgba(242,239,229,.28);--family-fg:#d7dbcf;--family-fg-strong:#fff;--family-bg:#162820;--family-top:2.75rem}
body{color:var(--fg);font:18px/1.65 Georgia,"Iowan Old Style",serif;background:radial-gradient(ellipse at 20% 0%,#2b4a3d,transparent 55%),radial-gradient(ellipse at 90% 100%,#284437,transparent 50%),var(--bg)}
a{color:var(--chalk)}.preview{background:#162820;color:var(--muted)}.sws-top{color:var(--muted)}
.hand{font-family:"Chalkboard SE","Bradley Hand","Segoe Print","Comic Sans MS",cursive}
.bhero{position:relative;min-height:min(86svh,50rem);display:flex;flex-direction:column;justify-content:flex-end;color:#fff;background:#0d1a14;overflow:hidden}
.bhero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 28%}
.bhero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,18,13,.7) 0,rgba(8,18,13,0) 5.5rem,rgba(8,18,13,0) 42%,rgba(8,18,13,.92) 100%)}
.bh-top{position:absolute;top:0;left:0;right:0;z-index:1;display:flex;flex-wrap:wrap;gap:.4rem 1.4rem;align-items:center;padding:.8rem 1.25rem;font:600 1rem system-ui,sans-serif}
.bh-top a{color:#fff;text-decoration:none;border-bottom:2px solid var(--chalk)}
.bh-text{position:relative;z-index:1;width:100%;max-width:66rem;margin:0 auto;padding:0 1.25rem 2rem}
.bh-role{margin:0;color:var(--chalk);font-size:1.45rem;font-weight:700}
.bh-name{font-weight:400;font-size:clamp(6rem,25vw,10.5rem);line-height:.85;margin:.1rem 0 .7rem;letter-spacing:-.045em;text-shadow:0 2px 24px rgba(0,0,0,.45)}
.bh-line{margin:0;max-width:32rem;font:600 1.2rem/1.45 system-ui,sans-serif}
.bh-cta{display:flex;flex-wrap:wrap;gap:.6rem 1.2rem;align-items:center;margin-top:1.1rem}
.bh-cta a.go{display:inline-block;background:var(--chalk);color:#14241c;font:700 1.05rem system-ui,sans-serif;padding:.75rem 1.3rem;border-radius:999px;text-decoration:none}
.bh-cta .credit{color:#eef0ea;font:1rem system-ui,sans-serif}.bh-cta .credit a{color:#fff}
main{max-width:66rem;margin:0 auto;padding:2.5rem 1.25rem 3rem}
.lab h2{font-weight:400;font-size:clamp(2.1rem,5vw,3.2rem);line-height:1.1;margin:0 0 .3rem}
.lab .sub{margin:0 0 1.2rem;color:var(--chalk);font-size:1.2rem}
.lab{border-bottom:3px solid #7a5534;padding-bottom:2rem}
.meet{display:grid;grid-template-columns:minmax(0,18rem) 1fr;gap:2.5rem;align-items:start;padding-top:2.5rem}
.face{margin:0}.face img{display:block;width:100%;height:auto;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.35)}.face figcaption{margin-top:.5rem;font:1rem system-ui,sans-serif}.face figcaption a{color:var(--muted)}
.drills{list-style:none;padding:0;margin:0;display:grid;gap:1.2rem}
.drills li{display:grid;grid-template-columns:5.5rem 1fr;gap:1rem;align-items:start;border-top:2px dashed var(--line);padding-top:1rem}.drills li:first-child{border-top:0;padding-top:0}
.drills .n{font-size:1.1rem;font-weight:700;color:var(--chalk);transform:rotate(-4deg)}
.drills h2{font-weight:400;font-size:1.7rem;margin:0}.drills p{margin:.2rem 0 0;color:var(--fg);font:500 1.1rem/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}
.cap{font:500 1rem/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--muted);margin:.6rem 0 0}
footer{border-top:3px solid #7a5534;margin-top:3rem;padding-top:1rem;font:.85rem/1.6 system-ui,sans-serif;color:var(--muted)}
@media (min-width:56rem){.bhero{min-height:min(84svh,46rem)}.bhero>img{left:auto;width:58%;object-position:50% 25%}.bhero::after{background:linear-gradient(0deg,rgba(8,18,13,.9) 0,rgba(8,18,13,0) 25%),linear-gradient(90deg,#0d1a14 0,#0d1a14 42%,rgba(13,26,20,0) 60%),linear-gradient(180deg,rgba(8,18,13,.7) 0,rgba(8,18,13,0) 5.5rem)}.bh-text{margin:0;padding:0 1.25rem 3.5rem max(1.25rem,calc((100vw - 66rem)/2 + 1.25rem));max-width:none;width:52%}.bh-top{padding-left:max(1.25rem,calc((100vw - 66rem)/2 + 1.25rem))}}
@media (max-width:50rem){.meet{grid-template-columns:1fr}.face{max-width:16rem}.drills li{grid-template-columns:1fr;gap:.2rem}}"""


def board(lang, home=False):
    """design.b round 5 / Dinis, 4 Dec: lead with a big photo of Richard and his name; the court lab under it."""
    t = T[lang]
    drills = "".join(f'<li{" id=\"contact\"" if k == "contact" else ""}><div class="n hand">{t["pz_drill"]} {i}</div><div><h2>{t[k + "_t"]}</h2><p>{t[k + "_d"]}</p></div></li>'
                     for i, k in enumerate(["coaching", "plays", "contact"], 1))
    alt = "Richard jumping for a smash at the World Padel Championships, Dubai 2022"
    body = f"""<header class="bhero">
<img src="/assets/photos/richard-hero-dubai.webp" width="845" height="1188" alt="{alt}" fetchpriority="high" decoding="async">
<nav class="bh-top" aria-label="Richard"><a href="/{path('board', lang, home)}plays/">{t['plays_t']}</a><a href="#contact">{t['reach']}</a></nav>
<div class="bh-text"><p class="bh-role hand">{t['coach']}</p><h1 class="bh-name">Richard</h1><p class="bh-line">{t['pz_h1']}</p>
<p class="bh-cta"><a class="go" href="#contact">{t['reach']}</a><span class="credit"><a href="{IG}">{t['photo_credit']}</a></span></p></div>
</header>
<main id="main">
<section class="lab" aria-labelledby="lab-h"><h2 id="lab-h">{t['pz_kicker']}</h2><p class="sub hand">{t['pz_board']}</p>{play('chalk', more=(t, 'board', lang, home))}</section>
<div class="meet">{photo(t, 'face', 'portrait', eager=False)}<ol class="drills">{drills}</ol></div>
{video_block(t)}
{footer()}
</main>"""
    if home:
        return page("board", lang, f"Richard, {t['coach'][0].lower() + t['coach'][1:]}", t["ideas"][0], BOARD_CSS, body, home=True)
    return page("board", lang, f"{T[lang]['names'][0]}: Richard", t["ideas"][0], BOARD_CSS, body)


# ------------------------------------------------------------------ 2. Passport: the international coach
PASS_CSS = """:root{--bg:#4a1620;--paper:#f3ecd9;--ink:#1f1b16;--muted:#2e2820;--red:#8c2232;--blue:#1d3f6e;--family-fg:#ecd9dc;--family-fg-strong:#fff;--family-bg:#4a1620;--family-top:2.75rem}
body{background:var(--bg);color:#ecd9dc;font:17px/1.55 "Iowan Old Style",Georgia,serif}
.spread{color:var(--ink)}
.preview{background:#36101a;color:#ecd9dc}.sws-top{color:#ecd9dc}.preview a{color:#fff}
main{max-width:64rem;margin:0 auto;padding:2rem 1rem 3rem}
.cover{text-align:center;color:#e9c97a;padding:1.5rem 0 2rem;letter-spacing:.3em;text-transform:uppercase;font-size:.95rem}
.cover h1{font-weight:400;letter-spacing:.12em;font-size:clamp(1.6rem,4vw,2.4rem);margin:.6rem 0 .4rem;color:#f1d98f}
.cover p{letter-spacing:0;text-transform:none;color:#ecd9dc;max-width:34rem;margin:.6rem auto 0;font-size:1rem}
.cover svg{width:5rem;height:auto}.cover .cs{fill:none}.cover .cl{fill:none;stroke:#e9c97a;stroke-width:2}.cover .cn{stroke:#e9c97a;stroke-width:3}
.spread{display:grid;grid-template-columns:1fr 1fr;background:var(--paper);border-radius:10px;box-shadow:0 20px 50px rgba(0,0,0,.45);margin:0 0 2rem;position:relative;
  background-image:repeating-radial-gradient(circle at 50% 50%,rgba(29,63,110,.05) 0 2px,transparent 2px 9px),linear-gradient(90deg,transparent 49.6%,rgba(0,0,0,.18) 50%,transparent 50.4%)}
.pg{padding:1.6rem 1.8rem 2.6rem;position:relative;min-width:0}.idgrid>*{min-width:0}.mrz{word-break:break-all}
.pg .no{position:absolute;bottom:.8rem;font:12px ui-monospace,Menlo,monospace;color:var(--muted)}.pg:first-child .no{left:1.8rem}.pg:last-child .no{right:1.8rem}
h2{font-size:.8rem;letter-spacing:.22em;text-transform:uppercase;color:var(--red);margin:0 0 1rem;font-family:system-ui,sans-serif}
.idgrid{display:grid;grid-template-columns:15rem 1fr;gap:1.6rem}
.photo{border:2px dashed var(--muted);border-radius:6px;aspect-ratio:3/4;display:grid;place-items:center;text-align:center;font-size:.8rem;color:var(--muted);padding:.5rem}
dl{margin:0;display:grid;gap:.45rem}dt{font:11px/1.2 system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}dd{margin:0;font-size:1.15rem}
.tba{color:var(--muted);font-style:italic;font-size:.95rem}
.mrz{grid-column:1/-1;font:15px/1.5 ui-monospace,"Courier New",monospace;letter-spacing:.02em;margin-top:1.2rem;color:var(--ink);overflow-wrap:anywhere}
.pg p,.pg dd{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;font-size:1.05rem}
.stamps{display:grid;grid-template-columns:repeat(auto-fill,minmax(9rem,1fr));gap:1rem}
@media (max-width:40rem){.stamps{display:flex;flex-wrap:wrap;gap:.6rem}.stamps .stamp{aspect-ratio:auto;border-radius:999px;padding:.45rem .9rem;letter-spacing:0;font-size:1rem;transform:none}.cover{padding:.6rem 0 1rem}.cover svg{width:3rem}.photo{aspect-ratio:auto;min-height:6rem}}
.stamp{aspect-ratio:1;border-radius:50%;border:3px double currentColor;display:grid;place-items:center;text-align:center;padding:1rem;font:700 .85rem/1.25 system-ui,sans-serif;text-transform:uppercase;letter-spacing:.06em}
.stamp small{display:block;font-weight:400;text-transform:none;letter-spacing:0;margin-top:.3rem}
.s1{color:var(--blue);transform:rotate(-8deg)}.s2{color:var(--red);transform:rotate(6deg);border-radius:14px}.s3{color:#2e6b3f;transform:rotate(-3deg)}
.blank{color:#8a7f6c;border-style:dashed;border-width:2px}
.pg p{color:var(--muted)}.pg .tbaline{color:var(--ink);margin-top:1rem;grid-column:1/-1}
footer{color:#ecd9dc;font:.85rem/1.6 system-ui,sans-serif;padding-top:1rem}footer a{color:#fff}
@media (max-width:52rem){.spread{grid-template-columns:1fr;background-image:repeating-radial-gradient(circle at 50% 50%,rgba(29,63,110,.05) 0 2px,transparent 2px 9px)}.pg+.pg{border-top:1px dashed #b9ab8e}.idgrid{grid-template-columns:1fr;gap:1rem}.idgrid .photo{max-width:17rem}.pg{padding:1.2rem 1rem 2.4rem}}
.photo{margin:0;border:0;padding:0;aspect-ratio:auto;display:block;text-align:left}.photo img{display:block;width:100%;height:auto;border:1px solid #8a7f6c;box-shadow:0 2px 6px rgba(0,0,0,.18);filter:saturate(.9) contrast(1.02)}.photo figcaption{font:1rem/1.3 system-ui,sans-serif;margin-top:.3rem}.photo figcaption a{color:var(--muted)}
.vid,.vid figcaption,.vid p{color:#f3e6e8}.vid a{color:#fff}.vid h2{color:#f1d98f}
@media (max-width:40rem){main{padding-top:.5rem}.cover{padding:0 0 .6rem}.cover svg{display:none}.cover h1{font-size:1.35rem;margin:.2rem 0 0}.idgrid .photo{max-width:none;margin:0 -1rem}.idgrid .photo img{border:0;border-radius:10px 10px 0 0;box-shadow:none}.idgrid .photo figcaption{padding:0 1rem}}"""


def passport(lang):
    t = T[lang]
    tba = f'<span class="tba">{t["tba"]}</span>'
    body = f"""<main id="main">
<div class="cover">{court_svg("emb", t["pp_cover"])}<h1>{t['pp_cover']}</h1><div>Richard</div></div>
<div class="spread">
 <section class="pg"><h2>{t['pp_id']}</h2>
  <div class="idgrid">{photo(t, 'photo', 'portrait')}
  <dl><dt>{t['pp_given']}</dt><dd>Richard</dd><dt>{t['pp_prof']}</dt><dd>{t['coach']}</dd></dl>
  <p class="tbaline">{t['pp_surname']}, {t['pp_langs'].lower()}, {t['pp_base'].lower()}: {t['tba']}</p>
  <p class="mrz" aria-hidden="true">P&lt;&lt;RICHARD&lt;&lt;PADEL&lt;COACH&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;</p></div>
  <span class="no">{t['pp_page']} 1</span></section>
 <section class="pg"><h2>{t['pp_visas']}</h2>
  <div class="stamps"><div class="stamp s1">{t['pp_v1']}</div><div class="stamp s2">{t['pp_v2']}</div><div class="stamp s3">{t['pp_v3']}</div></div>
  <p>{t['coaching_d']}</p><span class="no">{t['pp_page']} 2</span></section>
</div>
<div class="spread">
 <section class="pg"><h2>{t['plays_t']}</h2>{play('print', 'bandeja-and-recovery', more=(t, 'passport', lang, False))}<span class="no">{t['pp_page']} 3</span></section>
 <section class="pg"><h2>{t['pp_entries']}</h2><p class="tbaline">{t['pp_entries_d']}</p><h2>{t['contact_t']}</h2><p>{t['contact_d']}</p><span class="no">{t['pp_page']} 4</span></section>
</div>
{video_block(t)}
{footer()}
</main>"""
    return page("passport", lang, f"{t['names'][1]}: Richard", t["ideas"][1], PASS_CSS, body)


# ------------------------------------------------------------------ 3. Scouting report: the visitor first
SC_CSS = """:root{--bg:#e9e6df;--paper:#fdfcf7;--ink:#1d1d1b;--muted:#4f4c45;--red:#b3261e;--hi:#fff2a8;--family-top:2.75rem}
body{background:var(--bg);color:var(--ink);font:18px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}
.meta,.stamp,.opts label{font-family:ui-monospace,"SF Mono",Menlo,Consolas,monospace}
.preview{background:#d9d5cc;color:#2b2a27;font-family:system-ui,sans-serif}.sws-top{color:#2b2a27}.preview a{color:#1d1d1b}
main{max-width:56rem;margin:2rem auto 3rem;background:var(--paper);box-shadow:0 2px 0 #cfcab9,0 14px 40px rgba(0,0,0,.18);padding:2.5rem clamp(1.2rem,4vw,3.2rem) 2rem;position:relative}
.stamp{position:absolute;top:1.6rem;right:1.6rem;border:3px solid var(--red);color:var(--red);padding:.2rem .7rem;font:700 1rem system-ui,sans-serif;letter-spacing:.15em;text-transform:uppercase;transform:rotate(6deg)}
.meta{display:grid;grid-template-columns:auto 1fr;gap:.1rem 1rem;font-size:1.05rem;color:var(--ink);font-weight:500;border-bottom:2px solid var(--ink);padding-bottom:1rem;margin-bottom:1.5rem;max-width:30rem}
.meta b{font-weight:700}
h1{font:800 clamp(1.8rem,4.6vw,2.8rem)/1.1 system-ui,-apple-system,sans-serif;margin:0 0 .6rem;max-width:20ch}
.lede{color:var(--muted)}
h2{font:700 1rem system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;border-bottom:1px solid var(--ink);padding-bottom:.3rem;margin:2.2rem 0 1rem}
fieldset{border:0;padding:0;margin:0 0 1.2rem}legend{font-weight:700;margin-bottom:.5rem}
.opts{display:flex;flex-wrap:wrap;gap:.5rem}
.opts label{display:inline-flex;align-items:center;gap:.45rem;border:2px solid var(--ink);padding:.45rem .8rem;cursor:pointer;min-height:44px;background:#fff}
.opts input{accent-color:var(--red);width:1.1rem;height:1.1rem}
.opts label:has(input:checked){background:var(--hi)}
.rec{border:2px dashed var(--ink);padding:1rem 1.2rem;background:#fffbe6}
.rec p{margin:0}.rec .r{display:none}
.scout:has(#lv1:checked) .r1,.scout:has(#lv2:checked) .r2,.scout:has(#lv3:checked) .r3,.scout:has(#lv4:checked) .r4{display:block}
.scout:has(input[name=lv]:checked) .pick{display:none}.scout:has(#who2:checked) .rother{display:block}
.rec .r b{background:var(--hi)}
.redact{background:var(--ink);color:var(--paper);padding:0 .4rem;font-size:.85rem;letter-spacing:.05em}
.lines{list-style:none;padding:0;margin:0}.lines li{display:grid;grid-template-columns:12rem 1fr;gap:1rem;padding:.45rem 0;border-bottom:1px dotted #8b8579}
.lines span{color:var(--muted)}.lines .redact{color:var(--paper)}
.note{font-size:.85rem;color:var(--muted);margin-top:1rem}
footer{border-top:2px solid var(--ink);margin-top:2.5rem;padding-top:1rem;font:.85rem/1.6 system-ui,sans-serif;color:var(--muted)}
@media (max-width:40rem){.lines li{grid-template-columns:1fr;gap:0}.stamp{position:static;display:inline-block;margin-bottom:1rem}}
.head{display:flex;gap:1.2rem;align-items:flex-start;flex-wrap:wrap;margin-bottom:1rem}.head .meta{margin:0;border:0;padding:0}
.pic{margin:0;background:#fff;padding:.5rem .5rem .3rem;box-shadow:0 2px 8px rgba(0,0,0,.2);transform:rotate(-2deg);width:min(19rem,78vw)}.pic img{display:block;width:100%;height:auto}.pic figcaption{font:1rem/1.3 system-ui,sans-serif;margin-top:.3rem}.pic figcaption a{color:var(--muted)}
@media (max-width:40rem){main{margin:.5rem auto 2rem;padding:1rem .75rem 2rem}.stamp{position:absolute;top:1.8rem;right:1.4rem;z-index:1;margin:0;background:rgba(253,252,247,.92)}.head{display:block}.pic{width:auto;margin:0 .25rem;transform:rotate(-1deg)}.head .meta{margin-top:1rem}}"""


def scouting(lang):
    t = T[lang]
    lv = "".join(f'<label><input type="radio" name="lv" id="lv{i}"> {t["sc_l" + str(i)]}</label>' for i in range(1, 5))
    gl = "".join(f'<label><input type="radio" name="goal"> {t["sc_g" + str(i)]}</label>' for i in range(1, 4))
    recs = "".join(f'<p class="r r{i}"><b>{t["sc_l" + str(i)]}:</b> {t["sc_r" + str(i)]}</p>' for i in range(1, 5))
    body = f"""<main id="main" class="scout">
<div class="stamp" aria-hidden="true">{t['sc_stamp']}</div>
<div class="head">{photo(t, 'pic', 'portrait')}<div class="meta"><b>{t['sc_stamp']}</b><span>No. 001</span><b>{t['coach']}</b><span>Richard</span></div></div>
<h1>{t['sc_h1']}</h1><p class="lede">{lede(t['sc_lede'])}</p>
<h2>1. {t['sc_q1']} / {t['sc_q2']}</h2>
<fieldset><legend>{t['sc_q1']}</legend><div class="opts">{lv}</div></fieldset>
<fieldset><legend>{t['sc_q2']}</legend><div class="opts">{gl}</div></fieldset>
<fieldset><legend>{t['sc_q0']}</legend><div class="opts"><label><input type="radio" name="who"> {t['sc_me']}</label><label><input type="radio" name="who" id="who2"> {t['sc_other']}</label></div></fieldset>
<div class="rec" aria-live="polite"><p><b>{t['sc_rec']}</b></p><p class="pick">{t['sc_pick']}</p>{recs}<p class="r rother">{t['sc_other_r']}</p></div>
<p class="note">{t['sc_note']}</p>
<p class="note">{t['contact_d']}</p>
<h2>2. {t['sc_exhibit']}</h2>
{play('print', 'lob-to-take-net', more=(t, 'scouting', lang, False))}
{video_block(t)}
{footer()}
</main>"""
    return page("scouting", lang, f"{t['names'][2]}: Richard", t["ideas"][2], SC_CSS, body)


# ------------------------------------------------------------------ 4. The draw: progress, round by round
DR_CSS = """:root{--bg:#f1f3f6;--fg:#11203b;--muted:#46536a;--card:#fff;--acc:#ff5a1f;--acc-ink:#b23500;--line:#c7cfdb;--family-top:2.75rem;--family-fg:#d9e0ea;--family-fg-strong:#fff;--family-bg:#11203b}
body{background:var(--bg);color:var(--fg);font:17px/1.55 "Avenir Next","Segoe UI",system-ui,sans-serif}
a{color:var(--acc-ink)}.preview{background:#11203b;color:#d9e0ea}.sws-top{color:#d9e0ea}.preview a{color:#fff}
main{max-width:76rem;margin:0 auto;padding:2.5rem 1.25rem 3rem}
.kick{font-weight:800;letter-spacing:.24em;text-transform:uppercase;color:var(--acc-ink);font-size:.8rem}
h1{font-weight:900;font-size:clamp(2.4rem,6.5vw,4.6rem);line-height:.98;margin:.4rem 0 .8rem;letter-spacing:-.02em;max-width:16ch}
.lede{color:var(--muted);max-width:40rem}
.seed{display:inline-block;background:var(--fg);color:#fff;padding:.35rem .8rem;font-weight:700;font-size:.9rem;margin:.6rem 0 2rem}
.bracket{clear:both;display:grid;grid-template-columns:repeat(4,1fr);gap:0;list-style:none;padding:0;margin:0}
.round{position:relative;padding:0 1.4rem}
.round::after{content:"";position:absolute;right:0;top:50%;width:1.4rem;border-top:3px solid var(--acc)}
.round:last-child::after{display:none}
.round h2{font-size:.78rem;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);margin:0 0 .6rem}
.match{background:var(--card);border:1px solid var(--line);border-radius:8px;overflow:hidden;box-shadow:0 2px 8px rgba(17,32,59,.06)}
.match .row{display:flex;justify-content:space-between;padding:.55rem .8rem;border-bottom:1px solid var(--line);font-weight:700}
.match .row:last-of-type{border-bottom:0;color:var(--muted);font-weight:500}
.match .row span:last-child{font-variant-numeric:tabular-nums;color:var(--acc-ink)}
.match h3{font-size:1.25rem;margin:0;padding:.8rem .8rem .2rem;display:flex;align-items:center;gap:.5rem}
.match .num{display:inline-grid;place-items:center;width:1.8rem;height:1.8rem;border-radius:50%;background:var(--fg);color:#fff;font-size:1rem;flex:none}.match p{margin:0;padding:0 .8rem .8rem;color:var(--muted);font-size:.95rem}
.round:last-child .match{border:3px solid var(--acc)}
.trophy{display:block;width:2.6rem;margin:0 auto .4rem}
.row2{margin-top:3.5rem;max-width:52rem}.contact{margin-top:2.5rem}.contact h2{font-size:1.8rem;margin:0 0 .5rem;font-weight:900}.contact p{color:var(--muted)}
.row2 h2{font-size:1.8rem;margin:0 0 .5rem;font-weight:900}
.row2 p{color:var(--muted)}
footer{border-top:1px solid var(--line);margin-top:3rem;padding-top:1rem;font-size:.85rem;color:var(--muted)}
@media (max-width:56rem){.bracket{grid-template-columns:1fr;gap:1.4rem}.round{padding:0 0 0 1.4rem;border-left:3px solid var(--acc)}.round::after{display:none}.row2{grid-template-columns:1fr}}
.dhero{position:relative;margin:-1rem 0 2rem;border-radius:14px;overflow:hidden;background:#11203b;box-shadow:0 14px 40px rgba(17,32,59,.3)}
.dhero img{display:block;width:100%;height:min(62svh,34rem);object-fit:cover;object-position:46% 45%}
.dhero figcaption{position:absolute;left:0;right:0;bottom:0;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:.5rem 1rem;padding:1rem;background:linear-gradient(0deg,rgba(9,17,33,.85),rgba(9,17,33,0))}
.lt{display:flex;flex-direction:column;align-items:flex-start}.lt-tag{background:var(--acc);color:#11203b;font-weight:800;letter-spacing:.14em;text-transform:uppercase;padding:.2rem .6rem;font-size:1rem}
.lt-name{background:#fff;color:#11203b;font-weight:900;font-size:clamp(2.6rem,11vw,5.5rem);line-height:1;padding:.15rem .7rem .25rem;letter-spacing:-.02em}
.lt-credit{color:#fff;font-size:1rem}
@media (max-width:40rem){.dhero{margin:-2.5rem -1.25rem 1.2rem;border-radius:0}.dhero img{height:max(22rem,calc(100svh - 7rem));object-position:44% 50%}}"""


def draw(lang):
    t = T[lang]
    rounds = ""
    for i in range(1, 5):
        trophy = '<svg class="trophy" viewBox="0 0 40 40" aria-hidden="true"><path d="M10 4h20v8a10 10 0 0 1-20 0zM10 8H4a6 6 0 0 0 7 8M30 8h6a6 6 0 0 1-7 8M17 22h6v7h-6zM12 30h16v5H12z" fill="#ff5a1f"/></svg>' if i == 4 else ""
        rounds += (f'<li class="round"><h2>{t["dr_r" + str(i)]}</h2><div class="match">{trophy}'
                   f'<h3><span class="num" aria-hidden="true">{i}</span>{t["dr_r" + str(i) + "t"]}</h3><p>{t["dr_r" + str(i) + "d"]}</p></div></li>')
    body = f"""<main id="main">
<figure class="dhero"><img src="/assets/photos/richard-hero-madrid.webp" width="1030" height="680" alt="Richard playing a backhand on a World Padel Tour court in Madrid" fetchpriority="high" decoding="async">
<figcaption><span class="lt"><span class="lt-tag">{t['coach']}</span><span class="lt-name" aria-hidden="true">Richard</span></span><a class="lt-credit" href="{IG}">{t['photo_credit']}</a></figcaption></figure>
<div class="kick">{t['dr_kicker']} · {t['coach']}</div>
<h1>{t['dr_h1']}</h1><p class="lede">{lede(t['dr_lede'])}</p>
<div class="seed">{t['dr_seed']}</div>
<ol class="bracket">{rounds}</ol>
<section class="row2"><h2>{t['plays_t']}</h2>{play('broadcast', 'through-the-middle', more=(t, 'draw', lang, False))}</section>
<section class="contact"><h2>{t['contact_t']}</h2><p>{t['contact_d']}</p></section>
{video_block(t)}
{footer()}
</main>"""
    return page("draw", lang, f"{t['names'][3]}: Richard", t["ideas"][3], DR_CSS, body)


# ------------------------------------------------------------------ 5. The ticket: booking first
TK_CSS = """:root{--bg:#e3ee4d;--ink:#111;--muted:#3b3b36;--card:#fff;--family-fg:#eee;--family-fg-strong:#fff;--family-bg:#111;--family-top:2.75rem}
body{background:var(--bg);color:var(--ink);font:17px/1.5 "Helvetica Neue",Arial,system-ui,sans-serif}
a{color:var(--ink)}.preview{background:#111;color:#eee}.sws-top{color:#eee}.preview a{color:#fff}
main{max-width:60rem;margin:0 auto;padding:3rem 1rem}
.ticket{display:grid;grid-template-columns:1fr 13rem;background:var(--card);border-radius:18px;box-shadow:0 18px 40px rgba(0,0,0,.18);position:relative;overflow:hidden}
.ticket::before,.ticket::after{content:"";position:absolute;right:12.25rem;width:1.5rem;height:1.5rem;border-radius:50%;background:var(--bg)}
.ticket::before{top:-.75rem}.ticket::after{bottom:-.75rem}
.main{padding:2rem 2.2rem}
.admit{display:inline-block;border:2px solid var(--ink);border-radius:999px;padding:.15rem .8rem;font-weight:700;letter-spacing:.18em;text-transform:uppercase;font-size:.78rem}
h1{font-size:clamp(2.2rem,6vw,3.8rem);line-height:1;margin:.8rem 0 .6rem;letter-spacing:-.03em}
.lede{color:var(--muted);margin:0 0 1.4rem}
.fields{display:grid;grid-template-columns:repeat(3,1fr);border-top:2px solid var(--ink)}
.fields div{padding:.7rem .8rem .7rem 0;border-bottom:1px solid #ddd}
.fields b{display:block;font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
.fields span{font-weight:700;font-size:1.05rem}
.tbaline{color:var(--muted);font-style:italic;margin:.8rem 0 0}
.types{display:flex;gap:.5rem;flex-wrap:wrap;margin:1.2rem 0 0;list-style:none;padding:0}
.types li{border:2px solid var(--ink);border-radius:8px;padding:.35rem .9rem;font-weight:700}
.types li:first-child{background:var(--ink);color:#fff}
.stub{border-left:3px dashed #bbb;padding:2rem 1.2rem;display:flex;flex-direction:column;justify-content:space-between;gap:1rem;text-align:center}
.stub .big{font-size:1.4rem;font-weight:900;line-height:1.15;color:var(--ink);border:3px solid var(--ink);border-radius:12px;padding:.7rem}.toplays{font-weight:700}
.bar{height:4.5rem;background:repeating-linear-gradient(90deg,#111 0 2px,transparent 2px 4px,#111 4px 7px,transparent 7px 9px,#111 9px 10px,transparent 10px 13px)}
.book{font-weight:700}
.below{display:grid;grid-template-columns:1.3fr 1fr;gap:2rem;margin-top:2.5rem}
.below h2{font-size:.8rem;letter-spacing:.2em;text-transform:uppercase;margin:0 0 .6rem}
.below p{color:var(--muted)}
footer{border-top:2px solid var(--ink);margin-top:3rem;padding-top:1rem;font-size:.85rem;color:var(--muted)}
@media (max-width:46rem){.ticket{grid-template-columns:1fr}.ticket::before,.ticket::after{display:none}.stub{border-left:0;border-top:3px dashed #bbb}.fields{grid-template-columns:1fr 1fr}.below{grid-template-columns:1fr}.main{padding:1.5rem 1.2rem}main{padding:.75rem .75rem 3rem}}
.pic{margin:0 auto;width:100%;max-width:15rem}.pic img{display:block;width:100%;height:auto;aspect-ratio:3/4;object-fit:cover;border-radius:10px;filter:contrast(1.05)}.pic figcaption{margin-top:.4rem}
@media (max-width:46rem){.stub{order:-1;border-top:0;border-bottom:3px dashed #bbb;padding:0 0 1.2rem;gap:.8rem}.stub .pic{max-width:none}.stub .pic img{aspect-ratio:3/4;object-position:50% 30%;border-radius:12px 12px 0 0}.stub .pic figcaption{padding:0 1rem}}"""


def ticket(lang):
    t = T[lang]
    f = lambda k, v: f'<div><b>{t[k]}</b><span>{v}</span></div>'
    body = f"""<main id="main">
<div class="ticket">
 <div class="main"><span class="admit">{t['coach']}</span><h1>{t['tk_h1']}</h1><p class="lede">{t['coaching_d']}</p>
  <div class="fields">{f('tk_type', t['tk_t1'] + ' / ' + t['tk_t2'] + ' / ' + t['tk_t3'])}{f('tk_side', t['tk_side_v'])}{f('coach', 'Richard')}</div>
  <p class="tbaline">{t['tk_side']}: {t['tk_side_x']}</p>
  <p class="tbaline">{t['tk_venue']}, {t['tk_time'].lower()}, {t['tk_price'].lower()}: {t['tba']}</p>
</div>
 <div class="stub">{photo(t, 'pic', 'portrait')}<div class="big">{t['tk_book']}</div><a class="toplays" href="#prog">{t['plays_t']} <span aria-hidden="true">&#8595;</span></a></div>
</div>
<div class="below"><div><h2 id="prog">{t['tk_prog']}</h2>{play('studio', 'back-glass-defence', more=(t, 'ticket', lang, False))}</div>
<div><h2>{t['tk_terms']}</h2><p>{t['tk_terms_d']}</p><h2>{t['contact_t']}</h2><p>{t['contact_d']}</p></div></div>
{video_block(t)}
{footer()}
</main>"""
    return page("ticket", lang, f"{t['names'][4]}: Richard", t["ideas"][4], TK_CSS, body)


# ------------------------------------------------------------------ The Pro (design 1 in the picker): Richard's old site, brought up to date (Dinis, 4 Dec)
from pro_words import P as PW
for _c in T:  # design 6 joins the five in the picker and the index
    if len(T[_c]["names"]) == 5:
        T[_c]["names"].append(PW[_c]["name"]); T[_c]["ideas"].append(PW[_c]["idea"])

PRO_CSS = """:root{--bg:#002439;--surface:#06304a;--line:rgba(236,223,175,.28);--gold:#ECDFAF;--cream:#ECDFAF;--fg:#f4efe0;--muted:#c9c6b8;--family-fg:#c9c6b8;--family-fg-strong:#fff;--family-bg:#06304a;--family-top:2.75rem}
body{background:var(--bg);color:var(--fg);font:18px/1.65 system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--gold)}.preview{background:#001826;color:var(--muted)}.sws-top{color:var(--muted)}
.serif,.pro-nav .mono,.wm,.sec h2,.card b{font-family:"Cormorant Garamond","Cormorant","Trajan Pro",Garamond,"Iowan Old Style",Georgia,serif}
.pro-nav{position:sticky;top:0;z-index:30;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:1.5rem;padding:.6rem max(1.25rem,calc((100vw - 72rem)/2 + 1.25rem));background:rgba(0,36,57,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.pro-nav .mono{justify-self:start;display:block;line-height:0}.pro-nav .mono img{height:2.4rem;width:auto}
.pro-nav ul{display:flex;flex-wrap:wrap;justify-content:center;gap:.2rem 1.8rem;list-style:none;margin:0;padding:0}
.pro-nav ul a{color:var(--fg);text-decoration:none;font-size:1rem;display:inline-block;padding:.45rem 0}.pro-nav ul a:hover,.pro-nav ul a:focus-visible{color:var(--gold)}
.phero{position:relative;min-height:min(92svh,52rem);display:grid;place-items:center;text-align:center;overflow:hidden;background:#000;padding:4rem 1.25rem 3rem}
.phero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 25%;filter:grayscale(.35) brightness(.75)}
.phero::after{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,20,32,.4),rgba(0,20,32,.88) 75%),linear-gradient(180deg,rgba(0,36,57,.25),var(--bg))}
.ph-in{position:relative;z-index:1;max-width:60rem}
.kick{margin:0;color:var(--gold);text-transform:uppercase;letter-spacing:.32em;font-size:.95rem;font-weight:600}
.wm{margin:1rem 0 1.4rem;line-height:0}.wm img{display:inline-block;width:min(84vw,31rem);height:auto;filter:drop-shadow(0 4px 24px rgba(0,0,0,.55))}
.tag{margin:0 auto;max-width:40rem;font-size:clamp(1.1rem,2.6vw,1.35rem);color:var(--fg)}
.badges{display:flex;flex-wrap:wrap;justify-content:center;gap:.6rem;list-style:none;margin:1.6rem 0 0;padding:0}
.badges li{display:inline-flex;align-items:center;gap:.45rem;border:1px solid var(--line);background:rgba(0,36,57,.6);border-radius:999px;padding:.45rem 1rem;font-size:1rem}
.badges svg{width:1rem;height:1rem;color:var(--gold);flex:none}
.cta{display:flex;flex-wrap:wrap;justify-content:center;gap:.8rem;margin-top:1.8rem}
.cta a{display:inline-block;min-height:48px;padding:.75rem 1.5rem;border-radius:999px;font-weight:700;text-decoration:none;border:1px solid var(--gold);color:var(--gold)}
.cta a.main{background:var(--gold);color:#002439}.cta a:hover,.cta a:focus-visible{background:#fff;border-color:#fff;color:#002439}
.reel{position:relative;z-index:1;margin:2rem auto 0;width:min(78vw,19rem)}.reel video{display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:8px;border:1px solid var(--line);background:#001826;box-shadow:0 18px 50px rgba(0,0,0,.55)}.reel figcaption{margin-top:.5rem;font-size:.85rem;color:var(--muted);text-align:center}
@media (min-width:62rem){.phero{grid-template-columns:minmax(0,1fr) auto;gap:3rem;padding-left:max(1.25rem,calc((100vw - 72rem)/2 + 1.25rem));padding-right:max(1.25rem,calc((100vw - 72rem)/2 + 1.25rem))}.reel{margin:0;width:min(22rem,28vw)}}
.pcredit{position:absolute;z-index:1;right:1rem;bottom:.6rem;margin:0;font-size:.85rem;color:var(--muted)}.pcredit a{color:var(--muted)}
main{max-width:72rem;margin:0 auto;padding:0 1.25rem 3rem}
.sec{padding:4.5rem 0 1rem;scroll-margin-top:4rem}
.sec>.kick{font-size:.85rem}.sec h2{font-weight:500;font-size:clamp(2.2rem,5vw,3.4rem);line-height:1.05;margin:.4rem 0 1.6rem;color:var(--cream)}
.sec h2::after{content:"";display:block;width:3.5rem;height:2px;background:var(--gold);margin-top:1rem}
.prof{display:grid;grid-template-columns:minmax(0,20rem) minmax(0,1fr);gap:3rem;align-items:center}
.prof figure{margin:0}.prof img{display:block;width:100%;height:auto;border-radius:4px;border:1px solid var(--line);filter:grayscale(.15)}.prof figcaption{margin-top:.5rem;font-size:.9rem;color:var(--muted)}.prof figcaption a{color:var(--muted)}
.prof p{margin:0 0 1.1rem;font-size:1.2rem;line-height:1.7;max-width:40rem}.prof p:last-child{margin-bottom:0}
.cards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(15rem,1fr));gap:1rem}
@media (min-width:62rem){.cards{grid-template-columns:repeat(4,1fr)}}
.pgal{list-style:none;margin:0 0 3rem;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(14rem,1fr));gap:1rem}.pgal figure{margin:0}.pgal img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:50% 30%;border-radius:4px;border:1px solid var(--line)}.pgal figcaption{margin-top:.4rem;font-size:.9rem;color:var(--muted)}
.card{background:var(--surface);border:1px solid var(--line);border-top:2px solid var(--gold);padding:1.6rem 1.4rem}.card b{display:block;color:var(--gold);font-size:2.6rem;font-weight:600;line-height:1}.card span{display:block;margin-top:.6rem;color:var(--fg)}
.sec .vid{margin:0;max-width:none}.sec .prow{grid-template-columns:1fr 1fr;gap:1.2rem}.sec .prow img{aspect-ratio:4/3;object-fit:cover;object-position:50% 30%}.sec .vgrid{grid-template-columns:repeat(auto-fill,minmax(16rem,1fr))}.sec .vid h2{display:none}.sec .vgrid video,.sec .vgrid img,.sec .prow img{border-radius:4px}
.illus{color:var(--muted);font-size:1rem}
.cvd{max-width:40rem;font-size:1.2rem;line-height:1.7;margin:0}.cvl{justify-content:flex-start}
.reach p{max-width:38rem;color:var(--muted)}
footer{border-top:1px solid var(--line);margin-top:4rem;padding-top:1rem;font-size:.85rem;color:var(--muted)}footer a{color:var(--fg)}
@media (max-width:48rem){.pro-nav{display:flex;gap:.8rem}.pro-nav ul{gap:0 1rem}.sec .prow{grid-template-columns:1fr}.prof{grid-template-columns:1fr}.prof figure{max-width:15rem}.phero{min-height:auto;padding-top:5rem}}"""

TROPHY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7 3h10v2h3v3a4 4 0 0 1-4 4h-.3A5 5 0 0 1 13 14.9V18h3v3H8v-3h3v-3.1A5 5 0 0 1 8.3 12H8a4 4 0 0 1-4-4V5h3V3zm0 4H6v1a2 2 0 0 0 1.2 1.8L7 7zm10 0v2.8A2 2 0 0 0 18 8V7h-1z"/></svg>'

# Richard's photos from his Drive folder "Berna RB Web", shortlisted and approved by Dinis (4 Dec 2026); docs/keeper/media.md.
# (category index into PH cats, width, height)
GALLERY = [(0, 1200, 800), (0, 1200, 800), (0, 1200, 800), (0, 1200, 784), (0, 1200, 800), (0, 1200, 870), (0, 800, 1200), (0, 838, 1200),
           (1, 720, 973), (1, 654, 1024), (2, 825, 1200), (2, 845, 1200), (2, 848, 1200), (2, 849, 1200), (2, 845, 1200), (2, 848, 1200),
           (3, 720, 478), (3, 720, 478), (3, 720, 478), (4, 1200, 900)]


def pro(lang, home=False):
    t, w = T[lang], PW[lang]
    me = path("pro", lang, home)
    badges = "".join(f"<li>{TROPHY}{b}</li>" for b in w["badges"])
    cards = "".join(f'<li class="card"><b>{n}</b><span>{x}</span></li>' for n, x in w["cards"])
    bio = "".join(f"<p>{p}</p>" for p in w["bio"])
    alt = "Richard Brooks, World Padel Tour, Madrid"
    first = "en" if lang == "en" else "es"
    cvl = "".join(f'<a{" class=\"main\"" if c == first else ""} href="/assets/docs/richard-brooks-cv-{c}.pdf" hreflang="{c}" type="application/pdf">{w["cv"][c]}</a>' for c in sorted(("en", "es"), key=lambda c: c != first))
    cvl = f'<a class="main" href="{"/cv/" if lang == "en" else "/es/cv/"}">{w["cv"]["v"]}</a><a href="/cv/studio/">{w["cv"]["s"]}</a>' + cvl.replace(' class="main"', "")
    ph = w["photos"]
    gal = "".join(f'<li><figure><img src="/assets/photos/gallery/richard-{i:02d}.webp" width="{pw}" height="{phh}" alt="Richard Brooks: {ph['cats'][c]}" loading="lazy" decoding="async"><figcaption>{ph['cats'][c]}. {ph['credit']}</figcaption></figure></li>'
                  for i, (c, pw, phh) in enumerate(GALLERY, 1))
    body = f"""<nav class="pro-nav" aria-label="Richard Brooks"><a class="mono" href="/{me}" aria-label="Richard Brooks"><img src="/assets/brand/rb-monogram-cream.svg" width="358" height="291" alt=""></a>
<ul><li><a href="#profile">{w['profile']}</a></li><li><a href="#results">{w['results']}</a></li><li><a href="#gallery">{w['gallery']}</a></li><li><a href="#cv">{w['cv']['k']}</a></li><li><a href="/{me}plays/">{t['plays_t']}</a></li></ul></nav>
<header class="phero">
<img src="/assets/photos/richard-hero-madrid.webp" width="1030" height="680" alt="{alt}" fetchpriority="high" decoding="async">
<div class="ph-in"><p class="kick">{w['kicker']}</p>
<h1 class="wm"><img src="/assets/brand/rb-wordmark-cream.svg" width="407" height="227" alt="Richard Brooks"></h1>
<p class="tag">{w['tagline']}</p>
<ul class="badges">{badges}</ul>
<p class="cta"><a class="main" href="#results">{w['see']}</a><a href="/{me}plays/">{t['plays_t']}</a><a href="#gallery">{w['gallery']}</a></p></div>
<figure class="reel"><video src="/assets/video/richard-reel.mp4" poster="/assets/video/richard-reel-poster.webp" width="540" height="960" controls playsinline preload="none" aria-label="{w['reel']}"></video><figcaption>{w['reel_c']}</figcaption></figure>
<p class="pcredit"><a href="{IG}">{t['photo_credit']}</a></p>
</header>
<main id="main">
<section class="sec" id="profile" aria-labelledby="profile-h"><p class="kick">{w['profile']}</p><h2 id="profile-h">{w['profile_h']}</h2>
<div class="prof">{photo(t, 'face', 'portrait', eager=False)}<div>{bio}</div></div></section>
<section class="sec" id="results" aria-labelledby="results-h"><p class="kick">{w['results']}</p><h2 id="results-h">{w['results_h']}</h2><ul class="cards">{cards}</ul></section>
<section class="sec" id="cv" aria-labelledby="cv-h"><p class="kick">{w['cv']['k']}</p><h2 id="cv-h">{w['cv']['h']}</h2><p class="cvd">{w['cv']['d']}</p>
<p class="cta cvl">{cvl}</p></section>
<div class="sec" id="gallery"><p class="kick">{w['gallery']}</p><h2>{ph['h']}</h2><ul class="pgal">{gal}</ul><h2>{t['video_t']}</h2>{video_block(t)}</div>
<section class="sec" id="plays" aria-labelledby="plays-h"><p class="kick">{t['plays_t']}</p><h2 id="plays-h">{t['pz_kicker']}</h2><p class="illus">{t['illus']}</p>{play('broadcast', more=(t, 'pro', lang, home))}</section>
<section class="sec reach" id="contact" aria-labelledby="contact-h"><h2 id="contact-h">{t['reach']}</h2><p>{t['contact_d']}</p></section>
{footer()}
</main>"""
    title = w["title"] if home else f"{w['name']}: Richard Brooks"
    return page("pro", lang, title, w["idea"], PRO_CSS, body, home=home)


THEMES = {"pro": "broadcast", "board": "chalk", "passport": "print", "scouting": "print", "draw": "broadcast", "ticket": "studio"}


def plays_page(slug, lang, home=False):
    """The three plays, dressed in the chosen design, so a visitor who picked a design keeps it (Dinis, 4 Dec)."""
    import home as H
    t, s = T[lang], H.S[lang]
    css = {"pro": PRO_CSS, "board": BOARD_CSS, "passport": PASS_CSS, "scouting": SC_CSS, "draw": DR_CSS, "ticket": TK_CSS}[slug]
    items = "".join(f'<section class="pp-play"><h2>{i}. {a}</h2><p>{b}</p>{play(THEMES[slug], pid)}</section>'
                    for i, ((a, b), pid) in enumerate(zip(s["pl"], H.PIDS), 1))
    tr = f'<p class="tr">{s["tr"]}</p>' if s["tr"] else ""
    body = f"""<main id="main" class="pp">
<p class="pback"><a href="/{path(slug, lang, home)}">&larr; Richard</a></p>
<h1>{s['pt']}</h1><p>{s['pi']}</p><p>{s['pw']}</p>
{items}<p>{s['pf']}</p>{tr}
{footer()}
</main>"""
    return page(slug, lang, f"{s['pt']}: Richard", s["pd"], css + PP_CSS, body, home=home, sub="plays/")


PP_CSS = """
.pp{max-width:52rem;margin:0 auto;padding:2rem 1.25rem 3rem;background:none;color:inherit}
.pp h1{font-size:clamp(2rem,6vw,3rem);line-height:1.1;margin:.4rem 0 .8rem}.pp-play{margin:2.2rem 0}.pp-play h2{margin:0 0 .3rem}
.pback a{font-weight:700}.d-passport .pp a{color:#fff}.d-passport .pp h2{color:#f1d98f;letter-spacing:.04em}.d-passport .pp,.d-passport .pp p{color:#f3e6e8}"""


# ------------------------------------------------------------------ index
IX_CSS = """:root{--bg:#fbfaf7;--fg:#1d1d1b;--muted:#5d5c57;--accent:#2f6b4f;--line:#e4e1d8;--family-top:2.75rem}
@media (prefers-color-scheme:dark){:root{--bg:#141513;--fg:#ecebe6;--muted:#a8a69e;--accent:#7fc3a0;--line:#2c2d29;--family-bg:#1c1c1c;--family-fg:#b5b5b5;--family-fg-strong:#fff}}
body{background:var(--bg);color:var(--fg);font:18px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--accent)}.preview{border-bottom:1px solid var(--line);color:var(--muted)}
main{max-width:70rem;margin:0 auto;padding:3rem 1.25rem}
.mark{font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:700}
h1{font-size:clamp(2rem,6vw,3rem);line-height:1.1;margin:.4rem 0 1rem}p{color:var(--muted);max-width:48rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(19rem,45%),1fr));gap:1.4rem;margin:2.2rem 0;list-style:none;padding:0}
.card{display:block;border:1px solid var(--line);border-radius:14px;overflow:hidden;text-decoration:none;color:var(--fg);height:100%}
.card:hover,.card:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.sw{display:grid;place-items:center;aspect-ratio:16/9;font-size:1.5rem;font-weight:800;padding:1rem;text-align:center}
.sw1{background:#20362c;color:#f4d56a;font-family:"Chalkboard SE","Bradley Hand","Segoe Print",cursive;font-weight:400}
.sw2{background:#4a1620;color:#f1d98f;font-family:Georgia,serif;font-weight:400;letter-spacing:.2em;text-transform:uppercase;font-size:1.2rem}
.sw3{background:#fdfcf7;color:#b3261e;font-family:"Courier New",monospace;border-bottom:1px solid var(--line)}
.sw3 span{border:3px solid #b3261e;padding:.2rem .6rem;transform:rotate(5deg)}
.sw4{background:#11203b;color:#fff;font-weight:900}.sw4 span{border-bottom:4px solid #ff5a1f}
.sw5{background:#e3ee4d;color:#111}.sw5 span{background:#fff;border-radius:10px;padding:.5rem 1rem;box-shadow:0 6px 16px rgba(0,0,0,.15)}
.card img{display:block;width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;object-position:top;border-bottom:1px solid var(--line)}
.txt{display:block;padding:1rem 1.2rem 1.3rem}.txt strong{display:block;font-size:1.2rem}.txt .d{display:block;color:var(--muted);font-size:.95rem;margin-top:.3rem}
footer{margin-top:3rem;padding-top:1rem;border-top:1px solid var(--line);font-size:.85rem;color:var(--muted)}"""


def thumb(s, lang, i, t):
    f = f"assets/designs/{s}-{lang}.jpg"
    if os.path.exists("site/" + f):
        return f'<img src="/{f}" width="960" height="600" alt="" loading="lazy" decoding="async">'
    return f'<span class="sw sw{i + 1}"><span>{t["names"][NIX[s]]}</span></span>'


def index(lang):
    t = T[lang]
    cards = "".join(f'<li><a class="card" href="/{path(s, lang)}">{thumb(s, lang, i, t)}'
                    f'<span class="txt"><strong>{i + 1}. {t["names"][NIX[s]]}{" (" + t["is_home"] + ")" if s == HOME else ""}</strong><span class="d">{t["ideas"][i]}</span></span></a></li>' for i, s in enumerate(SLUGS))
    body = f"""<main id="main">
<div class="mark">{t['ix_mark']}</div><h1>{t['ix_h1']}</h1>
<p>{t['ix_lede']}</p><p>{t['ix_pick']}</p>
<ul class="grid">{cards}</ul>
<p>{t['ix_tr']}</p>
<p>As data: <a href="/designs/designs.json">designs.json</a>. Each design has its own link preview card.</p>
{footer()}
</main>"""
    html = head(t["ix_h1"], t["ix_lede"][:150], path("", lang), BASE_CSS + "\n" + IX_CSS, lang=hl(lang), alternates=alts(""))
    return html + f'<body>\n<a class="skip" href="#main">{SKIP[lang]}</a>\n{FAMILY}\n{preview(t, "", lang)}\n{body}\n</body>\n</html>\n'


def data():
    import json
    t = T["en"]
    return json.dumps({"about": "Five design previews for Richard's site, each a different idea, in five languages. Design 1, The Pro, is the home page.",
        "languages": [{"code": h, "path": p} for _, h, p, _ in LANGS],
        "designs": [{"id": s, "name": t["names"][NIX[s]], "idea": t["ideas"][NIX[s]], "url": U + path(s, "en"),
                     "languages": {h: U + path(s, c) for c, h, _, _ in LANGS},
                     "preview": U + f"assets/designs/{s}-en.jpg", "share_card": U + f"assets/share/design-{s}.jpg"} for i, s in enumerate(SLUGS)]},
        indent=1, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    write("site/designs/designs.json", data())
    for old in ["centre-court", "coachs-board", "clay-journal"]:  # the first round of previews, retired
        shutil.rmtree(f"site/designs/{old}", ignore_errors=True)
    for c, _, _, _ in LANGS:
        write(f"site/{path('', c)}index.html", index(c))
        write(f"site/{path('', c, True)}index.html", pro(c, home=True))
        write(f"site/{path('', c, True)}plays/index.html", plays_page("pro", c, home=True))
        shutil.rmtree("site/designs/scouting", ignore_errors=True)  # removed at Dinis's word, 4 Dec
        for slug, fn in zip(SLUGS, [pro, board, passport, draw, ticket]):
            write(f"site/{path(slug, c)}index.html", fn(c))
            write(f"site/{path(slug, c)}plays/index.html", plays_page(slug, c))
