const { chromium } = require('/home/shivam/Projects/tsa-study-site/web/node_modules/playwright-core');
const OUT = '/tmp/claude-1000/-home-shivam/fb9a3e2b-1651-462c-a730-d22bc248c697/scratchpad/visuals/';
const exe = process.env.HOME + '/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome';
(async () => {
  const [mode, file, name] = process.argv.slice(2);
  const b = await chromium.launch({ executablePath: exe });
  for (const [w, h, tag, dark] of [[1440, 900, 'desktop', false], [390, 844, 'phone', false], [390, 844, 'phonedark', true]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, colorScheme: dark ? 'dark' : 'light' });
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
    if (mode === 'svg') {
      const svg = require('fs').readFileSync(file, 'utf8');
      await p.setContent(`<html><body style="margin:0;background:${dark ? '#0f1013' : '#fafafa'};font-family:system-ui"><main style="max-width:760px;margin:0 auto;padding:16px"><div style="background:#fff;border-radius:10px;padding:12px;border:1px solid #ddd">${svg}</div></main></body></html>`);
      await p.screenshot({ path: OUT + name + '_' + tag + '.png', fullPage: true });
      const ov = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth);
      console.log(tag, 'overflow', ov);
    } else {
      await p.goto('file://' + file);
      const n = await p.evaluate(() => document.querySelector('.n').textContent);
      const total = +n.split(' of ')[1];
      for (let i = 0; i < total; i++) {
        if (tag === 'desktop' || i === 2 || (tag==='phone' && i===total-1)) await p.locator('#root').screenshot({ path: `${OUT}${name}_${tag}_step${i + 1}.png` });
        await p.click('[data-a=next]');
        await p.waitForTimeout(80);
      }
      const ov = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth);
      console.log(tag, 'steps', total, 'overflow', ov);
    }
    if (errs.length) console.log('ERRORS', errs);
    await p.close();
  }
  await b.close();
})();
