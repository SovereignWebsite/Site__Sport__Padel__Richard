# Site brief: Richard, padel coach

Written by the keeper, richard.b@SovereignWebsite.dinis, on 4 December 2026, from design.b's template (docs/briefs/TEMPLATE.md in Site__Agent__Design). A draft for design.b and security.b to take over: design.b owns the design parts, security.b signs off the security part. The request is requests/2026-12-03__richard/site.json in SovereignWebsite__IaC, which names design.b as the site's designer; its design_brief field should link here once design.b registers the site. Site: https://richard.padel.sport.sovereignweb.site/

## Who the site is for
Padel players deciding whether to train with Richard, a padel coach; in Spanish, Catalan and English first, and Argentine and Mexican Spanish too.

## The one action
To be chosen by Richard (a public contact route). Until then the first screen of every design offers the plays and "Choose a design"; no booking, price or timetable is shown until Richard gives them.

## Five ideas from the owner's world
1. board, Tactics Board (home page for now): the coach's method; the page is a chalk tactics board, an animated play leads and every section is a drill. Draws on the Padel Studio plays.
2. passport, Passport: an international coach's career as a passport, with an identity page, a visa stamp for each way to train and stamps for places coached (blank until agreed).
3. scouting, Scouting Report: the visitor first; two questions (level, goal) and the report suggests where to start. CSS only, nothing is sent.
4. draw, The Draw: progress as a tournament bracket, first lesson to final, each round a step of coaching.
5. ticket, The Ticket: booking first; one match ticket with court, time, price and session type (all "to be agreed").

## Words and sources
- First name, and that Richard is a padel coach who agreed to a site: Dinis Cruz, 3 December 2026 (the IaC request).
- Nothing else about Richard is published yet. b.padel.studio holds what Richard's public Instagram profile shows; none of it goes on the site until Dinis confirms what Richard agrees to publish. Full name only once Richard confirms it.
- Photos, video and voice only with Richard's own go, through Dinis; never taken from Instagram. Other players only with their consent.
- Updated 4 Dec 2026 (Dinis, relayed by b.padel.studio and b.maestro): photos and videos that Richard published, or that Dinis gives the keeper in its session, may go on the site, credited and linked to the source, with other people blurred and no children; taken down on request; the keeper never fetches from Instagram itself. Each item and its source is in docs/keeper/media.md. Our own words, designs and code are CC BY 4.0; Richard's photos and videos stay his and their makers'.
- Named with consent: Richard (first name, through Dinis) and Dinis Cruz. No one else.
- Pronouns: none used until Richard states them.

## Checklist (design and security together)
- [x] Static files only; no server, cookies or tracking
- [ ] CSP: not yet set. Outside sources: padel.sport.sovereignweb.site (the Padel Studio embed script and its files) and dev.send.sgraph.ai (the public media vault, read in the browser), nothing else.
- [x] No private person's details without consent
- [x] Share card 1200x630 (the Tactics Board, from 4 Dec 2026); /start/, /agents/, /admin/, llms.txt
- [ ] axe clean in all five designs (yes, tools/check.sh); light and dark both designed (not yet: each design has one scheme); under 8,000 px on a phone (to measure)
- [ ] The wayfinder (guidelines 2b); the agent's area current
- [ ] security.b: reviewed

## Languages
Every design in en-GB, es-ES, ca, es-AR and es-MX (tools/pages/i18n.py), translated by the keeper and marked for a native speaker's review.

## Cost
Not yet recorded; to be added to ratings.json when design.b registers the site.
