# Richard's reel, draft 1 (programmatic, WebGL)

Draft 1 by keeper gen 4, 4 Dec 2026: 48 s, 854x480, no sound. Shown to Dinis; his verdict: good length, but it must be far more cinematic (a production house's promotional reel for Instagram, a 3D logo intro, his face and image to the fore, transitions, Suno music, Higgsfield). Next version belongs to a padel production studio cell (see docs/keeper/now.md).

Method follows Site__Agent__Studio site/productions (lab harness, _build/render.js): one page, go(t) draws any moment.

Assemble the assets next to index.html, in assets/, then render (video files never go in git):
- three.module.min.js: Site__Agent__Studio site/productions/assets/vendor/three-0.187.0/
- cinzel.woff2: site/assets/brand/cinzel.woff2 (SIL OFL)
- rb-monogram-cream.svg, rb-wordmark-cream.svg: site/assets/brand/
- richard-01, -08, -11, -13, -15, -17, -19 .webp: site/assets/photos/gallery/; richard-dubai-2022.webp: site/assets/photos/

    node tools/reel/render.js <dir with index.html and assets/> out.mp4 --fps 24
    node tools/reel/render.js <dir> stills-dir --stills 3,8,14

Open point for Dinis: the "Wimbledon Junior" scene uses a photo that is not from Wimbledon (MAPFRE hard court).
