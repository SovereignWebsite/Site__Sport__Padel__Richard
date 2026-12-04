#!/usr/bin/env python3
"""Generate the live holding home page and the plays page in five languages:
site/index.html, site/plays/, and site/<lang>/, site/<lang>/plays/ for es, ca, es-ar, es-mx.
Run from the repository root: python3 tools/pages/home.py
Translations by the site agent, pending a native speaker's review (each page says so)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
from common import head, footer, FAMILY, write
from i18n import LANGS

CSS = re.search(r"<style>\n(.*?)</style>", open("site/start/index.html").read(), re.S).group(1)
CSS = CSS[CSS.index(":root"):]  # the page's own tokens; the family credit CSS comes from common
CSS = re.sub(r"/\* The Sovereign Website credit.*?\*/\n", "", CSS, flags=re.S)
CSS = re.sub(r"(?m)^\.family-credit[^\n]*\n(  [^\n]*\n)?", "", CSS)
CSS = re.sub(r"(\[data-family-credit[^\n]*\n|@media print\{\.family-credit[^\n]*\n|@media \(prefers-color-scheme:dark\)\{\.family-credit[^\n]*\n)", "", CSS)
CSS += """
:root{--family-top:2.2rem}
@media (prefers-color-scheme:dark){:root{--family-fg:#b5b5b5;--family-fg-strong:#fff;--family-bg:#1c1c1c}}
.langs{display:flex;flex-wrap:wrap;gap:.2rem .8rem;max-width:44rem;margin:.6rem auto 0;padding:0 1rem;font-size:.9rem}
.langs a[aria-current]{font-weight:700;text-decoration:none;color:var(--fg)}
.tr{font-size:.85rem;font-style:italic}"""

S = {
"en": dict(sub="Richard's own site as a padel coach.", h1="Richard, padel coach", soon="Coming soon",
    p="This site is being put together with Richard. Details of Richard's coaching, sessions and how to get in touch will appear here once Richard has agreed what to publish. Nothing goes on this site about Richard, or about any player, without their consent.",
    mean='Meanwhile, see <a href="{plays}">three padel plays, illustrated</a>.', plays="Plays", lang="Language", tr="",
    pt="Padel plays, illustrated", pd="Three animated padel plays, in teaching order. Illustrative examples until Richard adds plays of Richard's own.",
    pi="Three plays in teaching order. Each one animates on the court: press play, or drag the slider to step through it.",
    pw="<strong>These are illustrative examples from the Padel Studio library, not Richard's own plays.</strong> Richard's own will replace them when Richard has drawn and approved them.",
    pf='The plays are drawn by the <a href="https://padel.sport.sovereignweb.site/studio/">Padel Studio</a>. No cookies, no tracking.',
    pl=[("Serve and move to the net", "Win the net early: serve, then follow it in."), ("The lob to take the net", "Push the opponents back with a lob and move forward together."),
        ("Defending off the back glass", "Let the ball come off the glass and reset the point.")]),
"es": dict(sub="La web de Richard como entrenador de pádel.", h1="Richard, entrenador de pádel", soon="Próximamente",
    p="Esta web se está preparando con Richard. Los detalles de los entrenamientos de Richard, las sesiones y cómo ponerse en contacto aparecerán aquí cuando Richard haya acordado qué publicar. Nada sobre Richard, ni sobre ningún jugador, se publica en esta web sin su consentimiento.",
    mean='Mientras tanto, mira <a href="{plays}">tres jugadas de pádel ilustradas</a>.', plays="Jugadas", lang="Idioma",
    tr="Traducción preparada por el agente de la web; pendiente de revisión por un hablante nativo.",
    pt="Jugadas de pádel, ilustradas", pd="Tres jugadas de pádel animadas, en orden de aprendizaje. Ejemplos ilustrativos hasta que Richard añada las suyas.",
    pi="Tres jugadas en orden de aprendizaje. Cada una se anima en la pista: pulsa play o arrastra el control para verla paso a paso.",
    pw="<strong>Son ejemplos ilustrativos de la biblioteca de Padel Studio, no jugadas de Richard.</strong> Las de Richard las sustituirán cuando Richard las haya dibujado y aprobado.",
    pf='Las jugadas las dibuja <a href="https://padel.sport.sovereignweb.site/studio/">Padel Studio</a>. Sin cookies, sin seguimiento.',
    pl=[("Sacar y subir a la red", "Gana la red pronto: saca y sigue la bola hacia delante."), ("El globo para tomar la red", "Empuja a los rivales atrás con un globo y subid juntos."),
        ("Defender con el cristal de fondo", "Deja que la bola salga del cristal y reinicia el punto.")]),
"ca": dict(sub="El web de Richard com a entrenador de pàdel.", h1="Richard, entrenador de pàdel", soon="Properament",
    p="Aquest web s'està preparant amb Richard. Els detalls dels entrenaments de Richard, les sessions i com posar-s'hi en contacte apareixeran aquí quan Richard hagi acordat què publicar. Res sobre Richard, ni sobre cap jugador, es publica en aquest web sense el seu consentiment.",
    mean='Mentrestant, mira <a href="{plays}">tres jugades de pàdel il·lustrades</a>.', plays="Jugades", lang="Idioma",
    tr="Traducció preparada per l'agent del web; pendent de revisió per un parlant nadiu.",
    pt="Jugades de pàdel, il·lustrades", pd="Tres jugades de pàdel animades, en ordre d'aprenentatge. Exemples il·lustratius fins que Richard hi afegeixi les seves.",
    pi="Tres jugades en ordre d'aprenentatge. Cadascuna s'anima a la pista: prem play o arrossega el control per veure-la pas a pas.",
    pw="<strong>Són exemples il·lustratius de la biblioteca de Padel Studio, no jugades de Richard.</strong> Les de Richard les substituiran quan Richard les hagi dibuixat i aprovat.",
    pf='Les jugades les dibuixa <a href="https://padel.sport.sovereignweb.site/studio/">Padel Studio</a>. Sense galetes, sense seguiment.',
    pl=[("Servir i pujar a la xarxa", "Guanya la xarxa aviat: serveix i segueix la pilota endavant."), ("El globus per prendre la xarxa", "Fes recular els rivals amb un globus i pugeu junts."),
        ("Defensar amb el vidre del fons", "Deixa que la pilota surti del vidre i reinicia el punt.")]),
"es-ar": dict(sub="El sitio de Richard como entrenador de pádel.", h1="Richard, entrenador de pádel", soon="Muy pronto",
    p="Este sitio se está armando con Richard. Los detalles de los entrenamientos de Richard, las clases y cómo ponerse en contacto van a aparecer acá cuando Richard haya acordado qué publicar. Nada sobre Richard, ni sobre ningún jugador, se publica en este sitio sin su consentimiento.",
    mean='Mientras tanto, mirá <a href="{plays}">tres jugadas de pádel ilustradas</a>.', plays="Jugadas", lang="Idioma",
    tr="Traducción hecha por el agente del sitio; falta que la revise un hablante nativo.",
    pt="Jugadas de pádel, ilustradas", pd="Tres jugadas de pádel animadas, en orden de aprendizaje. Ejemplos ilustrativos hasta que Richard sume las propias.",
    pi="Tres jugadas en orden de aprendizaje. Cada una se anima en la cancha: tocá play o arrastrá el control para verla paso a paso.",
    pw="<strong>Son ejemplos ilustrativos de la biblioteca de Padel Studio, no jugadas de Richard.</strong> Las de Richard las van a reemplazar cuando Richard las haya dibujado y aprobado.",
    pf='Las jugadas las dibuja <a href="https://padel.sport.sovereignweb.site/studio/">Padel Studio</a>. Sin cookies, sin seguimiento.',
    pl=[("Sacar y subir a la red", "Ganá la red temprano: sacá y seguí la pelota hacia adelante."), ("El globo para tomar la red", "Mandá a los rivales atrás con un globo y suban juntos."),
        ("Defender con el vidrio del fondo", "Dejá que la pelota salga del vidrio y reiniciá el punto.")]),
"es-mx": dict(sub="El sitio de Richard como entrenador de pádel.", h1="Richard, entrenador de pádel", soon="Próximamente",
    p="Este sitio se está preparando con Richard. Los detalles de los entrenamientos de Richard, las sesiones y cómo ponerse en contacto aparecerán aquí cuando Richard haya acordado qué publicar. Nada sobre Richard, ni sobre ningún jugador, se publica en este sitio sin su consentimiento.",
    mean='Mientras tanto, mira <a href="{plays}">tres jugadas de pádel ilustradas</a>.', plays="Jugadas", lang="Idioma",
    tr="Traducción preparada por el agente del sitio; pendiente de revisión por un hablante nativo.",
    pt="Jugadas de pádel, ilustradas", pd="Tres jugadas de pádel animadas, en orden de aprendizaje. Ejemplos ilustrativos hasta que Richard agregue las suyas.",
    pi="Tres jugadas en orden de aprendizaje. Cada una se anima en la cancha: presiona play o arrastra el control para verla paso a paso.",
    pw="<strong>Son ejemplos ilustrativos de la biblioteca de Padel Studio, no jugadas de Richard.</strong> Las de Richard las reemplazarán cuando Richard las haya dibujado y aprobado.",
    pf='Las jugadas las dibuja <a href="https://padel.sport.sovereignweb.site/studio/">Padel Studio</a>. Sin cookies, sin rastreo.',
    pl=[("Sacar y subir a la red", "Gana la red pronto: saca y sigue la pelota hacia adelante."), ("El globo para tomar la red", "Empuja a los rivales hacia atrás con un globo y suban juntos."),
        ("Defender con el vidrio del fondo", "Deja que la pelota salga del vidrio y reinicia el punto.")]),
}
DESIGNS = {"en": "Designs", "es": "Diseños", "ca": "Dissenys", "es-ar": "Diseños", "es-mx": "Diseños"}
PIDS = ["serve-and-move-in", "lob-to-take-net", "back-glass-defence"]
SKIP = {"en": "Skip to content", "es": "Saltar al contenido", "ca": "Salta al contingut", "es-ar": "Saltar al contenido", "es-mx": "Saltar al contenido"}


def lp(lang):
    return dict((c, p) for c, _, p, _ in LANGS)[lang]


def hl(lang):
    return dict((c, h) for c, h, _, _ in LANGS)[lang]


def langs_nav(lang, sub, label):
    return f'<nav class="langs" aria-label="{label}">' + " ".join(
        f'<a href="/{p}{sub}" hreflang="{h}" lang="{h}"{" aria-current=\"page\"" if c == lang else ""}>{n}</a>' for c, h, p, n in LANGS) + "</nav>"


def top(lang, s, sub):
    return f"""<a class="skip" href="#main">{SKIP[lang]}</a>
{FAMILY}
<header class="top">
  <a class="name" href="/{lp(lang)}">{s['h1']}</a>
  <nav class="own" aria-label="{s['h1']}">
    <a href="/{lp(lang)}plays/">{s['plays']}</a>
    <a href="/designs/{lp(lang)}">{DESIGNS[lang]}</a>
    <a href="/start/">Start here</a>
    <a href="/agents/">Use with your AI</a>
  </nav>
</header>
{langs_nav(lang, sub, s['lang'])}"""


def home(lang):
    s = S[lang]
    tr = f'<p class="tr">{s["tr"]}</p>\n' if s["tr"] else ""
    body = f"""<body>
{top(lang, s, '')}
<main id="main">
<div class="mark">richard.padel.sport.sovereignweb.site</div>
<h1>{s['h1']}</h1>
<p>{s['sub']}</p>
<h2>{s['soon']}</h2>
<p>{s['p']}</p>
<p>{s['mean'].format(plays='/' + lp(lang) + 'plays/')}</p>
{tr}<p>This site was made by one request to the Sovereign Website pipeline. Its files, its history and its address are in a repository its owner controls, and can move anywhere.</p>
{footer()}
</main>
</body>
</html>
"""
    alts = [(h, p) for _, h, p, _ in LANGS]
    return head(s["h1"], s["sub"], lp(lang), CSS, lang=hl(lang), alternates=alts) + body


def plays(lang):
    s = S[lang]
    tr = f'<p class="tr">{s["tr"]}</p>\n' if s["tr"] else ""
    items = "".join(f'<h2>{i}. {t}</h2>\n<p>{c}</p>\n<div data-padel-play="{pid}" data-theme="chalk" data-view="top"></div>\n'
                    for i, ((t, c), pid) in enumerate(zip(s["pl"], PIDS), 1))
    body = f"""<body>
{top(lang, s, 'plays/')}
<main id="main">
<div class="mark">{s['plays']}</div>
<h1>{s['pt']}</h1>
<p>{s['pi']}</p>
<p>{s['pw']}</p>
{items}<p>{s['pf']}</p>
{tr}<script src="https://padel.sport.sovereignweb.site/studio/embed.js" defer></script>
{footer()}
</main>
</body>
</html>
"""
    alts = [(h, p + "plays/") for _, h, p, _ in LANGS]
    return head(f"{s['pt']}: {s['h1']}", s["pd"], lp(lang) + "plays/", CSS, lang=hl(lang), alternates=alts) + body


if __name__ == "__main__":
    for c, _, _, _ in LANGS:
        # the home page itself is now written by designs.py (the chosen design); home() stays for the plain fallback
        pass  # the Plays pages are written by designs.py, inside each design (plays() stays as the plain fallback)
