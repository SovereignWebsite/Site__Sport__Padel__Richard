For interactive editions and iPad access start with LIVE.md.

# CV Studio · 01 / Illustrated careers

Private Workshop prototype for Richard Brooks. Open out/Five-CVs.pdf first. Each page is a standalone A4 application. The individual PDFs and JPG proofs are beside it. Do not send all five to a recruiter.

## Choose a story

| Edition | When to use it | Visual grammar |
|---|---|---|
| 06 Atlas | Personal introduction | Five stops correspond to five courts. The scene is imaginary and the intervals are editorial. |
| 07 Anatomy | Performance coaching | Three layers of experience point into an exploded racket. The coaching strip shows selected dates at equal spacing. |
| 08 Double Act | A multi-sport club | Read across each section to compare playing and coaching. Rank numbers belong to different competitions. |
| 09 Clubhouse | Academy director or operator | Three responsibilities share a model club. The lower plot uses a linear year scale, with a dot for a single year. |
| 10 Tour Pass | Exhibition organiser or brand | A credential with selected projects, a real portrait and a scannable website link. Commercial roles are historical. |

## Edit locally

Extract the entire ZIP. Use Python 3.11 or 3.12 on a computer. In the folder containing this file, run the following in a terminal.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python edit.py
```

On Windows use py -m venv .venv and .venv\Scripts\activate.bat in Command Prompt for the first two lines. Installation needs package access. After installation the app runs locally. If a browser does not open, visit http://127.0.0.1:8726 on that computer. Stop with Ctrl+C. Do not expose this local development server to a network.

1. Choose an edition. Expand a section and change the shared profile or the copy. Keep placeholders such as {club}. Keep the website as a domain without the scheme or a trailing slash.
2. Choose Build five CVs. Wait for rendering, then inspect each updated preview and save a page, the set or the profile. The initial preview stays in place until a successful build. Failed builds may leave partial draft folders.
3. Successful drafts have a new directory under drafts/ with profile.json, individual pages and the set. Changes are private to that copy. Reload starts from the original profile. To promote a draft, back up profile.json, replace it with the accepted JSON and run python build.py to regenerate out/. This overwrites the baseline outputs.
4. For an offline pipeline run python build.py directly. Run python smoke.py with the editor stopped to test an isolated email change on all pages. Remove test drafts afterwards.

## Adapt this as a Factory component

Start with an approved source CV, a claim review like Editorial-notes.md and a portrait with permission. Record the provenance of each ranking and title. Never transfer Richard's awards, contact details, photo or endorsements to another subject. Photo-credits.md describes the wider source collection. Only profile-800.webp is included here.

The profile holds facts and tailored copy. Shared fields expand inside the copy. Some dates and names also appear in free text, so search and review all five after changes. Keep the number and order of entries in each array. Replace the portrait, country and credit too. These layouts are tailored to racket sports. For other professions edit the labels, sections, year range, heading sizes and coordinates in build.py. The two stacked names use the first and last words. Longer names and different scripts may require font and width changes.

Each entry in prompts.json corresponds to art/0.png through art/4.png. Generate each scene separately without lettering. Keep the aspect ratios and save approved outputs under the same names. A fresh generation will vary. For the Atlas and Clubhouse, adjust pin positions in the layout functions to the new image. The racket is conceptual. The court illustrations are fictional. Only the portrait shows Richard. The QR is a vector produced from the website field. The source images are bundled so a normal build requires no image API. Text, leader lines, charts, QR and links are drawn separately in the PDF.

## Release check

Confirm Richard approves all wording, including first-person copy, contact, credentials and historical affiliations. Check the live destination and scan a printed QR. Review the PDF at actual size for image/text intersections, clipping, timeline placement and diacritics. The renderer catches some width and line overruns. It cannot verify facts or every collision. PDF links are active. No live publication is configured. Retain font licences. Review PyMuPDF licensing before embedding in a commercial service.
