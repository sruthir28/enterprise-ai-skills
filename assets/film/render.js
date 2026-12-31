// Saves every frame of film.html into frames/.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const FPS = 30, PAGES = 4, out = path.join(__dirname, 'frames');
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  await Promise.all([...Array(PAGES)].map(async (_, k) => {
    const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
    await page.goto('file://' + path.join(__dirname, 'film.html'), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const total = Math.round(await page.evaluate(() => TOTAL) * FPS);
    for (let f = k; f < total; f += PAGES) {
      await page.evaluate(t => render(t), f / FPS);
      await page.screenshot({ path: path.join(out, String(f).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 95 });
    }
  }));
  await browser.close();
})();
