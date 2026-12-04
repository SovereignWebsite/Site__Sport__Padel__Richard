// Screenshot each design preview for the picker cards (960x600 JPEG per design and language) and its link
// preview card (1200x630 JPEG, under 300 KB, per design). Our own pages only: no one's photo is captured.
// Run from the repository root after building: node .github/ci/build.mjs && node tools/pages/shots.js
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const root = path.resolve('_site');
const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml' };
const server = http.createServer((q, r) => {
  let f = path.join(root, decodeURI(q.url.split('?')[0]));
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
}).listen(0);
const port = server.address().port;
const slugs = ['board', 'passport', 'scouting', 'draw', 'ticket', 'pro'];
const langs = { en: '', es: 'es/', ca: 'ca/', 'es-ar': 'es-ar/', 'es-mx': 'es-mx/' };
const hide = '.preview,.sws-top,.family-credit{display:none!important}';
(async () => {
  const b = await chromium.launch();
  fs.mkdirSync('site/assets/designs', { recursive: true });
  for (const s of slugs) for (const [l, p] of Object.entries(langs)) {
    const pg = await b.newPage({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 0.75 });
    await pg.goto(`http://localhost:${port}/designs/${s}/${p}`, { waitUntil: 'networkidle' });
    await pg.addStyleTag({ content: hide }); await pg.waitForTimeout(1500);
    await pg.screenshot({ path: `site/assets/designs/${s}-${l}.jpg`, type: 'jpeg', quality: 72 });
    if (l === 'en') {
      await pg.setViewportSize({ width: 1200, height: 630 }); await pg.waitForTimeout(500);
      const pc = await b.newPage({ viewport: { width: 1200, height: 630 } });
      await pc.goto(`http://localhost:${port}/designs/${s}/`, { waitUntil: 'networkidle' });
      await pc.addStyleTag({ content: hide }); await pc.waitForTimeout(1500);
      await pc.screenshot({ path: `site/assets/share/design-${s}.jpg`, type: 'jpeg', quality: 70 }); await pc.close();
    }
    await pg.close(); console.log('shot', s, l);
  }
  await b.close(); server.close();
})();
