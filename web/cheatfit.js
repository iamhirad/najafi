// node cheatfit.js page.html -- find, for each .side, the largest font size (pt) whose content
// still fits on one A4 page (no overflow columns, tables inside the width). Prints JSON.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1400 } });
  await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle', timeout: 120000 });
  await p.evaluate(() => document.fonts.ready);
  await p.emulateMedia({ media: 'print' });
  const sizes = await p.evaluate(() => {
    const out = [];
    document.querySelectorAll('.side').forEach(side => {
      const cols = side.querySelector('.cols');
      const top = side.querySelector('.top');
      const fits = fs => {
        side.style.setProperty('--fs', fs + 'pt');
        const colsOk = cols.scrollWidth <= cols.clientWidth + 1 && cols.scrollHeight <= cols.clientHeight + 1;
        const topOk = !top || top.scrollWidth <= top.clientWidth + 1;
        return colsOk && topOk;
      };
      let lo = 4.5, hi = 10;
      for (let i = 0; i < 18; i++) {
        const mid = (lo + hi) / 2;
        if (fits(mid)) lo = mid; else hi = mid;
      }
      const fs = Math.floor(lo * 100) / 100;
      fits(fs);
      // formulas that had to shrink to fit their column (shown smaller than the text around them)
      const gap = parseFloat(getComputedStyle(cols).columnGap) || 0;
      const cw = (cols.clientWidth - 2 * gap) / 3;
      const shrunk = [];
      cols.querySelectorAll('mjx-container > svg').forEach(svg => {
        const old = svg.style.maxWidth;
        svg.style.maxWidth = 'none';
        const w = svg.getBoundingClientRect().width;
        svg.style.maxWidth = old;
        if (w > cw * 0.985) {
          const par = svg.closest('p, td, th') || svg.parentElement;
          shrunk.push({ ratio: +(cw / w).toFixed(2), text: (par.textContent || '').trim().slice(0, 60) });
        }
      });
      out.push({ fs, shrunk });
    });
    return out;
  });
  console.log(JSON.stringify(sizes));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
