// PW=/path/to/playwright-core node scripts/banner/render.cjs  (needs Google Chrome)
const { chromium } = require(process.env.PW || 'playwright-core');
const path = require('path');
const root = path.join(__dirname, '../..');
const page = 'file://' + path.join(__dirname, 'banner.html');
const jobs = [
  ['assets/banner-light', 'wide', 'light', 1280, 420, 2], ['assets/banner-dark', 'wide', 'dark', 1280, 420, 2],
  ['assets/banner-compact-light', 'compact', 'light', 640, 400, 2], ['assets/banner-compact-dark', 'compact', 'dark', 640, 400, 2],
  ['assets/social-preview', 'social', 'light', 1280, 640, 1], ['plugins/spiral/.claude-plugin/icon', 'icon', 'light', 512, 512, 2],
];
(async () => {
  const b = await chromium.launch({ channel: 'chrome' });
  await Promise.all(jobs.map(async ([name, v, theme, w, h, dsf]) => {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: dsf });
    await p.goto(`${page}?v=${v}&theme=${theme}`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `${root}/${name}.png` });
  }));
  await b.close();
})();
