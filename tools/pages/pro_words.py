"""Words for design 6, "The Pro": Richard's old site brought up to date (Dinis, 4 Dec 2026, in keeper gen 3's session).
Facts cleared by Dinis in that session (full name; the old site's badges and tagline; the record from richardbrooks.es).
Each fact is as Richard's own sites state it: richardbrooks.es /biography and /results, read 4 Dec 2026, and the old site's
hero (ATP career high 1036 is only there). Languages are left out: richardbrooks.es does not list them."""

EN = dict(
    kicker="Tennis and padel",
    tagline="From Wimbledon Junior to the World Padel Tour: a life in racket sports",
    badges=["Former top 100, World Padel Tour", "Former top 100, ITF Junior", "ATP career high 1036"],
    profile="Profile", results="Results", gallery="Gallery", see="See results",
    profile_h="A life in racket sports",
    bio=["Richard played the ITF junior circuit, reaching 91 in the world junior ranking, and played Wimbledon Junior in 1998 and 1999.",
         "In tennis he has coached on the WTA tour: Jelena Janković, a former world number 1, and Tamira Paszek, a former world number 26.",
         "In padel he played the World Padel Tour, reaching 79 in its professional ranking, and the World Padel Championships in Qatar in 2020 and Dubai in 2022."],
    results_h="Career record",
    cards=[("91", "ITF world junior ranking"), ("1998, 1999", "Wimbledon Junior"), ("1036", "ATP career high"),
           ("79", "World Padel Tour ranking"), ("2020, 2022", "World Padel Championships, Qatar and Dubai"),
           ("2014", "Champion, Valencian Community Master"), ("WTA", "Coach to Jelena Janković and Tamira Paszek"), ("2012", "Champion, International Padel Challenge, London and Lisbon")],
    name="The Pro", idea="Richard's old site, brought up to date: his navy and cream, his name as the logo, his record first.",
    title="Richard Brooks: tennis and padel",
    reel="Richard Brooks: reel", reel_c="Reel, 34 s. Photos and video: Richard Brooks. Music and background made with AI.",
)
ES = dict(
    kicker="Tenis y pádel",
    tagline="De Wimbledon Junior al World Padel Tour: una vida en deportes de raqueta",
    badges=["Ex top 100 del World Padel Tour", "Ex top 100 ITF Junior", "Mejor ranking ATP: 1036"],
    profile="Perfil", results="Resultados", gallery="Galería", see="Ver resultados",
    profile_h="Una vida en deportes de raqueta",
    bio=["Richard jugó el circuito júnior de la ITF, donde llegó al puesto 91 del ranking mundial júnior, y disputó Wimbledon Junior en 1998 y 1999.",
         "En el tenis ha sido entrenador en el circuito WTA: Jelena Janković, ex número 1 del mundo, y Tamira Paszek, ex número 26 del mundo.",
         "En el pádel jugó el World Padel Tour, donde llegó al puesto 79 del ranking profesional, y los Mundiales de Pádel de Catar 2020 y Dubái 2022."],
    results_h="Trayectoria",
    cards=[("91", "Ranking mundial júnior ITF"), ("1998, 1999", "Wimbledon Junior"), ("1036", "Mejor ranking ATP"),
           ("79", "Ranking del World Padel Tour"), ("2020, 2022", "Mundiales de Pádel, Catar y Dubái"),
           ("2014", "Campeón del Máster de la Comunidad Valenciana"), ("WTA", "Entrenador de Jelena Janković y Tamira Paszek"), ("2012", "Campeón del International Padel Challenge, Londres y Lisboa")],
    name="El profesional", idea="La web antigua de Richard, puesta al día: su azul marino y crema, su nombre como logotipo y su trayectoria primero.",
    title="Richard Brooks: tenis y pádel",
    reel="Richard Brooks: vídeo", reel_c="Vídeo, 34 s. Fotos y vídeo: Richard Brooks. Música y fondo hechos con IA.",
)
CA = dict(
    kicker="Tennis i pàdel",
    tagline="De Wimbledon Junior al World Padel Tour: una vida en esports de raqueta",
    badges=["Ex top 100 del World Padel Tour", "Ex top 100 ITF Junior", "Millor rànquing ATP: 1036"],
    profile="Perfil", results="Resultats", gallery="Galeria", see="Veure resultats",
    profile_h="Una vida en esports de raqueta",
    bio=["Richard va jugar el circuit júnior de l'ITF, on va arribar al lloc 91 del rànquing mundial júnior, i va disputar Wimbledon Junior el 1998 i el 1999.",
         "En el tennis ha estat entrenador al circuit WTA: Jelena Janković, ex número 1 del món, i Tamira Paszek, ex número 26 del món.",
         "En el pàdel va jugar el World Padel Tour, on va arribar al lloc 79 del rànquing professional, i els Mundials de Pàdel de Qatar 2020 i Dubai 2022."],
    results_h="Trajectòria",
    cards=[("91", "Rànquing mundial júnior ITF"), ("1998, 1999", "Wimbledon Junior"), ("1036", "Millor rànquing ATP"),
           ("79", "Rànquing del World Padel Tour"), ("2020, 2022", "Mundials de Pàdel, Qatar i Dubai"),
           ("2014", "Campió del Màster de la Comunitat Valenciana"), ("WTA", "Entrenador de Jelena Janković i Tamira Paszek"), ("2012", "Campió de l'International Padel Challenge, Londres i Lisboa")],
    name="El professional", idea="El web antic de Richard, posat al dia: el seu blau marí i crema, el seu nom com a logotip i la seva trajectòria primer.",
    title="Richard Brooks: tennis i pàdel",
    reel="Richard Brooks: vídeo", reel_c="Vídeo, 34 s. Fotos i vídeo: Richard Brooks. Música i fons fets amb IA.",
)
PH = {"en": dict(h="Photos", credit="Photo: Richard Brooks", cats=["adidas padel photo shoot", "Padel", "Tennis", "International Padel Challenge, Lisbon 2012", "Wimbledon"]),
      "es": dict(h="Fotos", credit="Foto: Richard Brooks", cats=["Sesión de fotos de adidas padel", "Pádel", "Tenis", "International Padel Challenge, Lisboa 2012", "Wimbledon"]),
      "ca": dict(h="Fotos", credit="Foto: Richard Brooks", cats=["Sessió de fotos d'adidas padel", "Pàdel", "Tennis", "International Padel Challenge, Lisboa 2012", "Wimbledon"])}
for _k, _v in (("en", EN), ("es", ES), ("ca", CA)):
    _v["photos"] = PH[_k]
# Richard's own CVs, in English and Spanish, given by Dinis in cl-1.site.padel-richard's session, 13 Dec 2026 ("Ok here are the latest docs I received from Richard, can you put them on the site?"); docs/keeper/media.md.
CV = {"en": dict(k="CV", h="Richard's CV", d="Richard's own CV: his tennis and padel rankings, results, coaching and work since 1994.",
                 en="Download in English (PDF, 2.3 MB)", es="Download in Spanish (PDF, 2.3 MB)", v="See the visual CV", s="CV Studio: five editions"),
      "es": dict(k="Currículum", h="El currículum de Richard", d="El currículum de Richard, escrito por él: sus rankings y resultados de tenis y pádel, sus jugadores y su trabajo desde 1994.",
                 en="Descargar en inglés (PDF, 2,3 MB)", es="Descargar en español (PDF, 2,3 MB)", v="Ver el currículum visual", s="CV Studio: cinco ediciones (en inglés)"),
      "ca": dict(k="Currículum", h="El currículum de Richard", d="El currículum de Richard, escrit per ell: els seus rànquings i resultats de tennis i pàdel, els seus jugadors i la seva feina des del 1994.",
                 en="Descarregar en anglès (PDF, 2,3 MB)", es="Descarregar en castellà (PDF, 2,3 MB)", v="Veure el currículum visual (en castellà)", s="CV Studio: cinc edicions (en anglès)")}
for _k, _v in (("en", EN), ("es", ES), ("ca", CA)):
    _v["cv"] = CV[_k]
P = {"en": EN, "es": ES, "ca": CA, "es-ar": ES, "es-mx": ES}
