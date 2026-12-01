// Screenshots und PDF mit Playwright.
//   node capture.cjs shot <url> <out.png> [desktop|mobile]
//   node capture.cjs pdf <in.html> <out.pdf>
const { chromium } = require('playwright');
const { pathToFileURL } = require('node:url');
const { resolve } = require('node:path');

(async () => {
const [mode, src, out, view = 'desktop'] = process.argv.slice(2);
if (!mode || !src || !out) { console.error('Usage: shot <url> <out.png> [desktop|mobile] | pdf <in.html> <out.pdf>'); process.exit(1); }

const browser = await chromium.launch();
try {
  if (mode === 'shot') {
    const size = view === 'mobile' ? { width: 390, height: 844 } : { width: 1440, height: 900 };
    const page = await browser.newPage({ viewport: size, deviceScaleFactor: 2, colorScheme: process.env.SCHEME || 'light' });
    await page.goto(src, { waitUntil: 'networkidle' });
    await page.waitForTimeout(800); // Animationen auslaufen lassen
    await page.screenshot({ path: out });
  } else if (mode === 'pdf') {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(resolve(src)).href, { waitUntil: 'networkidle' });
    await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  } else throw new Error('Unknown mode: ' + mode);
  console.log('OK', out);
} finally { await browser.close(); }
})().catch(e => { console.error(e.message); process.exit(1); });
