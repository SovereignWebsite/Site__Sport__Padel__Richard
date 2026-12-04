# Walkthrough PDF for Richard: what it is and how to rebuild it

- **What**: "Richard Brooks: your website, a guided tour", 15 pages, A4 landscape, in the site's dark and gold. A guided tour of everything on richard.padel.sport.sovereignweb.site (home page, profile and results, gallery, plays, phones, five languages, the five designs, the behind-the-scenes pages), what is left out on purpose, and nine questions for Richard.
- **Why**: Dinis asked for it in keeper gen 3's session (https://claude.ai/code/session_015gaHdeixZRk7UBadfnF47C, 4 Dec 2026, about 15:48Z, event 24ece783): the site has too much content for Richard to take in by himself, so a walkthrough with questions at the end.
- **Made by**: cl-8.padel.richard-keeper-3@dinis, 4 Dec 2026, from the site as live at a5b13f9. Given to Dinis in that session. **Not recorded as sent to Richard**: Dinis has not said so.
- **Content**: only what the public site already shows, plus the questions. Nothing private, no contact details, nothing unannounced.

## Files
- `Richard-Brooks-website-tour.pdf`: the PDF as given to Dinis.
- `tour.html`: its source (all the words are here; edit them here).
- `shots.js`: takes the screenshots tour.html uses, from the built site, into `img/` next to it.
- `topdf.js`: renders tour.html to the PDF with Playwright's Chromium.

## Rebuild (from the repository root)
```
node .github/ci/build.mjs                                   # builds _site/
node docs/keeper/walkthrough/shots.js docs/keeper/walkthrough/img
node docs/keeper/walkthrough/topdf.js "$PWD/docs/keeper/walkthrough/tour.html" "$PWD/docs/keeper/walkthrough/Richard-Brooks-website-tour.pdf"
```
`img/` is not committed (screenshots are rebuilt from the site). Check the page count stays 15 (`pdfinfo`). After the site changes, rebuild so the screenshots match it.
