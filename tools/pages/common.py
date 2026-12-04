import re
"""Shared parts of the generated pages: head with link-preview tags, the family credit, footer. Seeded from site/index.html."""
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
@media (prefers-reduced-motion:reduce){.moving{display:none}}
body .sws-top,body .sws-version{font-size:1rem}"""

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

FOOT_TEXT = ('A sovereign website, made with the <a href="https://sovereignwebsite.org/">open pattern</a>. Source: '
             '<a href="https://github.com/SovereignWebsite/Site__Sport__Padel__Richard">github.com/SovereignWebsite/Site__Sport__Padel__Richard</a>.')


def footer(extra=""):
    return f"<footer>\n{SITE_LINKS}\n{extra}{FOOT_TEXT}</footer>"


def min_font(css):
    """design.b round 1: no text under 16 px. Raises every font size below 1rem (or 16px) to 1rem."""
    def small(n, u):
        n = float(n)
        return (u == "rem" and n < 1) or (u == "px" and n < 16)
    css = re.sub(r"font-size:(\d*\.?\d+)(rem|px)", lambda m: "font-size:1rem" if small(*m.groups()) else m.group(0), css)
    return re.sub(r"(font:(?:(?:\d{3}|italic|normal|bold)\s+)*)(\d*\.?\d+)(rem|px)", lambda m: m.group(1) + ("1rem" if small(m.group(2), m.group(3)) else m.group(2) + m.group(3)), css)


def head(title, desc, path, css, lang="en-GB", noindex=False, alternates=None, site_name="Richard, padel coach", image=None, image_alt="Richard, padel coach"):
    img = image or CARD
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    alt = "".join(f'<link rel="alternate" hreflang="{h}" href="{U}{p}">\n' for h, p in (alternates or []))
    loc = lang.replace("-", "_")
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<meta property="og:type" content="website">
<meta property="og:site_name" content="{site_name}">
<meta property="og:locale" content="{loc}">
<meta property="og:url" content="{U}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{image_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{img}">
<link rel="canonical" href="{U}{path}">
{alt}<script src="/assets/menus.js" defer></script>
<style>
{min_font(FAMILY_CSS)}
{min_font(css)}
</style>
</head>
"""


def write(path, html):
    import os
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(html)
    print("wrote", path)
