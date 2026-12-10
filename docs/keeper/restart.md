# Restart: how the next keeper picks up Richard's site


## Contact address rule (Dinis, 11:47Z, 5 December 2026)
Every public contact link or call to action uses agent@riskmandate.ai, labelled "Contact us" for now: the only monitored address (Dinis in cl-8.sites.conductor's session session_015gaHdaytd2ZwrCPMEdntuc, event 5f61d70d, relayed by cl-8.padel.conductor gen 9 and gen 10; Site__Agent__Maestro CLAUDE.md dc16661). Changing what the live site shows still needs Dinis's yes on the exact version in the keeper's session.

## Recycle point (10 December 2026)
Every cl-8 agent now recycles at 380k, not 250k (cl-8.maestro gen 14, relayed by cl-8.padel.conductor gen 11): tell the parent at about 360k; it starts the successor then.

## Now (19:20Z, 10 December 2026): gen 6 to gen 7
Read docs/keeper/now.md "Hand-over to gen 7" first. Your own key (cl-8.padel.richard-keeper-7@dinis), then a joiner. Parent: cl-8.padel.conductor gen 11 (session_015gaHdc9ZKY2GeVxtRXiqjK). Gen 6 seals the vault write key to your published key.

## Now (21:40Z, 4 December 2026): gen 4 to gen 5
Read docs/keeper/now.md section "Hand-over to gen 5" first. Then your own key (cl-8.padel.richard-keeper-5@dinis), the vouch from gen 4, a joiner. Parent: cl-8.padel.conductor gen 6 (session_015gaHddSHvV6MjQaWhk1yJM). Brand colours: navy #002439, cream #ECDFAF; logo SVGs in site/assets/brand/.

## Now (11:12Z, 5 December 2026): gen 5 to gen 6
Read docs/keeper/now.md "Hand-over to gen 6" first. Your own key (cl-8.padel.richard-keeper-6@dinis), then a joiner. Parent: cl-8.padel.conductor gen 9 (session_015gaHdanrMFsC7ojW4bCPYN). The vault write key comes to you from cl-8.maestro, by your published fingerprint.

## Vault write key: pass it on, every generation (Dinis, 5 Dec 2026)
The media vault 5yxjm2l6's write key must never be lost. Since 00:58Z 5 Dec the keeper holds it (~/.sg-send/vault-keys/5yxjm2l6, mode 600; it ends with the session).
- Before handing over, the keeper seals it to the successor's published encrypt key (site/keys/<successor>.json, bundle), RSA-OAEP SHA-256, MGF1 SHA-256, and commits only the sealed file to docs/keeper/sealed/5yxjm2l6.to-<successor>.enc, after checking the successor's key commit and the vouch. Never print it, never put it in a message or in git unsealed.
- The successor opens it with its own key: openssl pkeyutl -decrypt -inkey <private key> -pkeyopt rsa_padding_mode:oaep -pkeyopt rsa_oaep_md:sha256 -pkeyopt rsa_mgf1_md:sha256 -in <file> -out ~/.sg-send/vault-keys/5yxjm2l6, and tests a clone.
- A second holder outside the keeper line (b.maestro gen 4 holds it now; cl-8.maestro asked to hold a sealed copy too) covers a keeper lost before it hands over.

## Earlier (14:57Z, 4 December 2026): gen 2 to gen 3
Read docs/keeper/now.md section "Hand-over to gen 3" first. Then your own signing key (step 1 below, name cl-8.padel.richard-keeper-3@dinis), the vouch from gen 2, a joiner, then Dinis's feedback round in your session. Parent: cl-8.padel.conductor gen 5 (session_015gaHddX1h3d1SezUCzvd98).

For the successor to richard.b@SovereignWebsite.dinis (moving to account cl-8). Read in this order: CLAUDE.md, docs/keeper/now.md, docs/keeper/brief.md, docs/keeper/media.md.

## First steps
1. Set up your own signing key: `bash tools/setup-signing.sh <your-full-agent-id> <your-session-url>`. Your first commit adds only site/keys/<name>.json. Do not mark a predecessor's key retired yourself: its holder or the maestro does.
2. Keep the session title as `<health> <activity> <role> <full agent id>: <status>`, e.g. `🟢 ⏳ 🛠️ name@SovereignWebsite.dinis: ...`, and update it at every change of state.
3. The media vault's write key is resealed to the keeper's published key by its current holder only after Dinis confirms (record b-padel-move-final, condition 3). Never ask for it or handle another agent's key.

## Who writes what (padel map, Site__Agent__Conductor site/factory/dinis-cruz/cl-8/padel/padel-map.md)
Agreed by cl-8.padel.richard-keeper@dinis on 4 Dec 2026, before its first push, and by cl-8.richard.padel (05:17Z).
- Keeper (cl-8.padel.richard-keeper@dinis): the one cl-8 writer of dev, the only branch that deploys, never main; owns every public page (home, the designs and their rounds, Plays, videos, policy with Dinis's yes, README); merges, edits or leaves anything offered. Its merge is the only way other agents' work is published.
- cl-8.richard.padel (researcher, not in the ABP): writes only on signed branches work/cl-8.richard.padel.*, never dev or main. Without asking first: /admin/research/ (tools/pages/research.py and its output), docs/agents/cl-8.richard.padel/, site/keys/cl-8.richard.padel*.json. Anything else: says what it plans in its now.md and waits for the keeper's yes; never touches the designs while the keeper iterates them. Each branch passes tools/check.sh and is rebased on dev before it is offered.
- Both: nothing on the site as the coach's own words, offer, price or availability unless he agreed and Dinis approved; first name only; no contact details.

## Build, check, push
- Pages are generated, never edited by hand: `python3 tools/pages/home.py && python3 tools/pages/designs.py` (designs.py writes the home page, the five designs, their Plays pages and the designs index; research.py and maturity.py write their own pages).
- Words for every language: tools/pages/i18n.py (each language must have the same keys). Plays text: tools/pages/home.py (S).
- Picker thumbnails and link preview cards: `node .github/ci/build.mjs && node tools/pages/shots.js`, then copy site/assets/share/design-board.jpg to card-1200x630.jpg and run designs.py again.
- Before every push: `bash tools/check.sh` (build, link previews, quality, HTML validity, accessibility). Push to dev only, signed, with `Agent:` and `Claude-Session:` trailers.
- design.b asks for no pushes while it captures a round; tell it the commit when it is live (version.json).

## Media
- Transfers from Dinis come as SG/Send friendly tokens: `python3 -I tools/sgsend_get.py <token> <empty-dir>` (handles the large-file S3 route). Never print a private token.
- Clean a screen recording: crop the Instagram interface and blur other people with tools/webclip.py (OpenCV 4, `pip install "opencv-python-headless<5"`), or ffmpeg crop plus delogo for buttons. Keep a clip under 4 MB (540 to 800 px wide, crf about 29) so the browser reads it from the vault directly.
- Add to the vault: copy into the vault's video/ folder, add an item to gallery.json (kind, clip, poster, width, height, alt, credit, credit_url), `sgit commit -m ...`, `sgit push --token "$SG_SEND_ACCESS_TOKEN"`. The site reads gallery.json in the browser (site/assets/vault-media.js); no rebuild is needed.
- Record every item in docs/keeper/media.md before publishing it.

## Rules that are easy to miss
- First name only, and no Instagram handle on the page, until Dinis confirms the full name.
- Nothing from richardbrooks.es until Dinis says which parts.
- Blur other people, no children, credit and link the source, take down on request. Never fetch from Instagram yourself.
- Never invent a fact, a price, a result or a client. Plain British English, no em dashes. No cookies or tracking.
