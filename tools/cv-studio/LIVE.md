# CV Studio 0.2 • Interactive editions 06 + 07

Open out/Richard-Live.html in a JavaScript-enabled browser. All fonts, artwork, shaders and 23 photos are embedded. No account, remote script or tracker is needed. Biography links open Richard’s external site. The supplied HTML excludes his email. Keep the source kit private as the PDF workflow still contains it.

## On iPad

The Files preview may block JavaScript. For Safari use a trusted private Wi-Fi network with both devices connected. Extract the kit on the computer and install the requirements as in README.md. Run python ipad.py and scan the displayed QR with the iPad camera. If auto-detection fails, run python ipad.py followed by the computer's Wi-Fi IPv4 address, for example python ipad.py 192.168.1.23. Only use your own address. Allow local network access if asked. Devices on guest Wi-Fi may be isolated.

The helper serves only the interactive HTML at a random address over unencrypted HTTP. Anyone with the URL on that network can access the file while running. Do not use public Wi-Fi or forward ports. Stop with Ctrl+C after loading. The tab remains interactive until reloaded. The editor remains on localhost.

## Explore

- Atlas. Tap a court, swipe sideways on the scene or play the tour. Explore magnifies the selected area. The ball follows a symbolic route. The landscape is fictional.
- Anatomy. Drag to orbit, slide Split to separate the racket, then choose Competition, Coaching or Leadership. Reset restores the default angle. The layers are metaphors. A static artwork replaces the model if WebGL is unavailable.
- Choose a thumbnail and tap the large photograph to open the archive. Swipe or use arrows to browse. Photographs illustrate themes and do not necessarily record the exact adjacent event. See live/photos/SOURCES.md for credits.

## Produce another edition

Run python edit.py. Build a draft and choose Open interactive CV. Every draft gets its own HTML file alongside the PDFs. To regenerate just the main HTML from profile.json run python interactive.py with standard Python. Edit live/template.html for layout and live/render.js for behaviour, photo groups, route coordinates and shaders. Keep five stops and three layers. The archive uses the first filename segment as the key. Update the photo captions, credits, groups, diagram and approval notes before reusing for another client. Review tablet orientations, link destinations and all copy before release.

live/check.js is an optional browser test to run after load in a local development copy. It exercises all stops, gallery, layers and slider, checks WebGL errors and reports viewport dimensions in the title. Never include it in the release script.
