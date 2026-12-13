// Prints the CV pages to A4 PDFs with the pre-installed Playwright Chromium. Serve site/ first:
//   python3 -m http.server 8765 -d site &   then   node tools/cv/pdf.js [outdir]
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2] || 'site/assets/docs';
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [u, l] of [['/cv/', 'en'], ['/es/cv/', 'es']]) {
    await p.goto('http://localhost:8765' + u, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: `${out}/richard-brooks-cv-2026-${l}.pdf`, format: 'A4', printBackground: true, preferCSSPageSize: true });
    console.log('wrote', `${out}/richard-brooks-cv-2026-${l}.pdf`);
  }
  await b.close();
})();
