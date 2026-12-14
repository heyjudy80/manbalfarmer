// cards.py가 만든 jobs.json의 HTML을 PNG로 찍음
const { chromium } = require('playwright'); const jobs = require(require('path').resolve(process.argv[2]));
(async () => { const b = await chromium.launch(); const pg = await b.newPage();
  for (const [h, out, w, hgt, full] of jobs) { await pg.setViewportSize({ width: w, height: hgt });
    await pg.goto('file://' + h, { waitUntil: 'networkidle' }); await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: out, fullPage: full }); console.log(out.split('/').pop()); }
  await b.close(); })();
