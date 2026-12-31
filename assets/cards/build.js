// Makes one card per skill from a single template.
// New skill: add a line to CARDS, then run: node assets/cards/build.js   (needs Playwright)
const { chromium } = require('playwright');
const path = require('path');

const I = '#14121f', W = '#ffffff', HOT = '#ff6b4a';
// Color follows the kind of skill.
const KIND = { think: ['#ffc629', I], write: ['#12b886', I], people: ['#2f46ff', W], decks: ['#7a3cff', W] };

// folder, kind, name (2 short lines), what you get (6 words at most), picture
const CARDS = [
  ['issue-tree-builder', 'think', 'Issue|Tree', 'Break a messy problem down.', 'tree'],
  ['hypothesis-tree', 'think', 'Hypothesis|Tree', 'Bet on an answer. Test it.', 'tests'],
  ['scpr-framework', 'think', 'SCPR|Story', 'Make your case in four beats.', 'steps'],
  ['synthesis', 'think', 'Synthesis', 'Turn messy notes into three insights.', 'funnel'],
  ['prioritization', 'think', 'Prioritize', 'Rank what comes first.', 'bars'],
  ['ai-use-case-scorer', 'think', 'AI Use|Cases', 'Find the AI ideas worth doing.', 'score'],
  ['data-insights-simple', 'think', 'Data|Insights', 'Seven answers from any spreadsheet.', 'line'],
  ['decision-memo-builder', 'write', 'Decision|Memo', 'Get a yes or no.', 'memo'],
  ['top-down-memo', 'write', 'Top-Down|Memo', 'Lead with the answer.', 'pyramid'],
  ['storyline-builder', 'write', 'Storyline', 'Every slide title makes a point.', 'story'],
  ['stakeholder-map', 'people', 'Stakeholder|Map', 'Know who to win over.', 'map'],
  ['meeting-prep-kit', 'people', 'Meeting|Prep', 'Walk in ready.', 'check'],
  ['workshop-designer', 'people', 'Workshop|Designer', 'Leave with a decision.', 'agenda'],
  ['mckinsey-charts', 'decks', 'McKinsey|Charts', 'PowerPoint charts you can edit.', 'waterfall'],
  ['deck-pipeline', 'decks', 'Deck|Pipeline', 'From storyline to finished deck.', 'deck'],
  ['mckinsey-critic', 'decks', 'McKinsey|Critic', 'Tough feedback before they see it.', 'grade'],
];

// Pictures are drawn on a 680 x 440 canvas. `f` is the card's text color.
const box = (x, y, w, h, c = W, r = 18, more = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}" ${more}/>`;
const dot = (x, y, r, c = W) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`;
const link = (d, c, w = 12) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const word = (x, y, s, size, c = I) => `<text x="${x}" y="${y}" font-size="${size}" font-weight="850" text-anchor="middle" fill="${c}">${s}</text>`;
const tick = (x, y, c = I) => link(`M${x - 22} ${y}L${x - 6} ${y + 17}L${x + 24} ${y - 18}`, c, 13);
const cross = (x, y, c = W) => link(`M${x - 18} ${y - 18}L${x + 18} ${y + 18}M${x + 18} ${y - 18}L${x - 18} ${y + 18}`, c, 13);
const curve = (x1, y1, x2, y2, c) => link(`M${x1} ${y1}C${(x1 + x2) / 2} ${y1} ${(x1 + x2) / 2} ${y2} ${x2} ${y2}`, c);
const PIC = {
  tree: f => [70, 220, 370].map(y => curve(210, 220, 400, y, f)).join('') + box(0, 150, 220, 140, I) + word(110, 247, '?', 84, W) + box(400, 20, 280, 100) + box(400, 170, 280, 100) + box(400, 320, 280, 100),
  tests: f => [110, 340, 570].map(x => link(`M340 130V215H${x}V300`, f)).join('') + box(150, 0, 380, 150, I) + word(340, 104, 'Yes, if…', 78, W) + dot(110, 350, 80) + tick(110, 350) + dot(340, 350, 80) + tick(340, 350) + dot(570, 350, 80, HOT) + cross(570, 350, I),
  steps: () => ['S', 'C', 'P', 'R'].map((s, i) => box(i * 175, 300 - i * 100, 155, 140 + i * 100, i === 3 ? I : W) + word(i * 175 + 78, 395 - i * 100, s, 92, i === 3 ? W : I)).join(''),
  funnel: f => [[30, 50], [110, 130], [40, 210], [150, 30], [180, 220], [90, 300], [210, 330], [30, 390], [240, 120], [160, 410]].map(([x, y]) => dot(x, y, 24)).join('') + link('M310 220H410M375 180L415 220L375 260', f, 16) + [70, 220, 370].map((y, i) => dot(570, y, 68, I) + word(570, y + 27, i + 1, 76, W)).join(''),
  bars: () => [680, 470, 300, 110].map((w, i) => box(0, i * 112, w, 90, i ? I : W)).join('') + word(620, 69, '1', 76),
  score: () => [9, 6, 3].map((n, r) => [...Array(10)].map((_, i) => dot(32 + i * 68, 70 + r * 150, 27, i < n ? (r ? I : W) : '#14121f2b')).join('')).join(''),
  line: f => link('M10 400L150 300L270 340L430 160L540 200', f, 22) + link('M540 200L640 60', f, 22) + dot(640, 60, 48) + dot(640, 60, 22, HOT) + link('M10 435H670', f, 8),
  memo: () => `<g transform="rotate(-4 340 220)">${box(150, -10, 380, 470, W, 14)}${box(195, 40, 240, 40, I, 8)}${[120, 160, 200, 260, 300].map((y, i) => box(195, y, i % 2 ? 210 : 290, 18, '#cfcdd8', 9)).join('')}${box(195, 350, 290, 74, HOT, 16)}${word(340, 405, 'Yes / No', 50)}</g>`,
  pyramid: () => `<path d="M340 0L430 130H250Z" fill="${W}"/><path d="M238 148H442L532 278H148Z" fill="${I}"/><path d="M136 296H544L640 435H40Z" fill="${I}"/>` + word(340, 118, '!', 80),
  story: f => [0, 1, 2].map(i => box(i * 235, 90 + (i % 2) * 40, 210, 200, i === 2 ? I : W) + box(i * 235 + 22, 116 + (i % 2) * 40, 150, 26, i === 2 ? W : I, 8) + box(i * 235 + 22, 156 + (i % 2) * 40, 100, 26, i === 2 ? W : I, 8)).join('') + link('M20 395H650M610 355L652 395L610 435', f, 14),
  map: f => link('M20 0V420H680', f) + box(360, 0, 320, 200, '#ffffff33', 24) + dot(520, 100, 72, '#ffc629') + dot(230, 110, 58, HOT) + dot(450, 310, 48) + dot(160, 310, 36) + dot(290, 345, 30),
  check: () => [0, 1, 2].map(i => box(0, i * 155, 680, 130, i === 2 ? '#ffffff33' : W, 26) + (i === 2 ? `<circle cx="75" cy="${i * 155 + 65}" r="34" fill="none" stroke="${W}" stroke-width="10"/>` : dot(75, i * 155 + 65, 40, '#ffc629') + tick(75, i * 155 + 65)) + box(150, i * 155 + 50, [420, 300, 360][i], 30, i === 2 ? W : I, 10)).join(''),
  agenda: () => [[0, 250, W, 'Frame'], [160, 330, W, 'Debate'], [430, 250, '#ffc629', 'Decide']].map(([x, w, c, s], i) => box(x, i * 155, w, 130, c, 26) + word(x + w / 2, i * 155 + 86, s, 62)).join(''),
  waterfall: f => [[0, 230, 210, W], [140, 130, 100, '#ffc629'], [280, 50, 80, '#ffc629'], [420, 50, 90, HOT], [560, 140, 300, W]].map(([x, y, h, c]) => box(x, y, 115, h, c, 8)).join('') + link('M0 440H680', f, 8),
  deck: () => `<g transform="rotate(-9 200 260)">${box(0, 110, 420, 260, '#c9b8ff', 14)}</g><g transform="rotate(-2 340 230)">${box(120, 80, 440, 270, W, 14)}</g><g transform="rotate(6 440 230)">${box(230, 70, 440, 270, I, 14)}${word(450, 235, 'Done.', 110, '#ffc629')}</g>`,
  grade: () => box(90, 0, 440, 440, W, 20) + [70, 120, 170].map((y, i) => box(135, y, [300, 350, 220][i], 24, '#cfcdd8', 10)).join('') + link('M130 215Q210 190 300 212T440 205', HOT, 12) + dot(520, 310, 120, HOT) + word(520, 350, 'B+', 116),
};

const card = ([, kind, name, line, pic]) => {
  const [bg, fg] = KIND[kind], lines = name.split('|');
  const size = Math.min(128, 1130 / Math.max(...lines.map(s => s.length)));
  return `<style>*{margin:0;box-sizing:border-box}body{width:800px;height:1000px;background:${bg};color:${fg};font-family:Archivo,sans-serif;position:relative;overflow:hidden}
  svg{position:absolute;left:60px;top:80px;overflow:visible;font-family:Archivo}div{position:absolute;left:58px;right:40px;bottom:58px}
  h1{font-size:${size}px;font-weight:850;font-stretch:112%;letter-spacing:-.045em;line-height:.93}p{font-size:54px;font-weight:650;line-height:1.1;letter-spacing:-.015em;margin-top:26px;height:119px;text-wrap:balance}</style>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&display=block">
  <svg width="680" height="440">${PIC[pic](fg)}</svg><div><h1>${lines.join('<br>')}</h1><p>${line}</p></div>`;
};

(async () => {
  const browser = await chromium.launch();
  await Promise.all(CARDS.map(async c => {
    const page = await browser.newPage({ viewport: { width: 800, height: 1000 } });
    await page.setContent(card(c), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const wide = await page.evaluate(() => { const h = document.querySelector('h1'), p = document.querySelector('p'); return h.scrollWidth > h.clientWidth || p.scrollHeight > p.clientHeight + 4; });
    if (wide) console.log(`${c[0]}: text does not fit, shorten it`);
    await page.screenshot({ path: path.join(__dirname, c[0] + '.png') });
  }));
  await browser.close();
  console.log(`Made ${CARDS.length} cards`);
})();
