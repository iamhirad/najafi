// node cheatfit.js page.html -- fit every .side of the cheat sheet onto one A4 page.
// 1) the largest font size (pt, capped at FS_MAX) that fits ALL sides -> one shared size;
// 2) per side, the largest spacing factor --sp (line height, gaps) that still fits.
// Also reports formulas that had to shrink to fit their column. Prints JSON.
const { chromium } = require('playwright');
const FS_MAX = 9.0;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1400 } });
  await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle', timeout: 120000 });
  await p.evaluate(() => document.fonts.ready);
  await p.emulateMedia({ media: 'print' });
  const out = await p.evaluate(FS_MAX => {
    const sides = [...document.querySelectorAll('.side')];
    const fits = (side, fs, sp) => {
      side.style.setProperty('--fs', fs + 'pt');
      side.style.setProperty('--sp', sp);
      const cols = side.querySelector('.cols');
      const top = side.querySelector('.top');
      const colsOk = cols.scrollWidth <= cols.clientWidth + 1 && cols.scrollHeight <= cols.clientHeight + 1;
      const topOk = !top || top.scrollWidth <= top.clientWidth + 1;
      return colsOk && topOk;
    };
    const search = (ok, lo, hi, steps) => {
      for (let i = 0; i < steps; i++) {
        const mid = (lo + hi) / 2;
        if (ok(mid)) lo = mid; else hi = mid;
      }
      return lo;
    };
    // 1) shared font size
    let fs = FS_MAX;
    sides.forEach(side => {
      if (!fits(side, fs, 1)) fs = search(v => fits(side, v, 1), 4.5, fs, 16);
    });
    fs = Math.floor(fs * 20) / 20;
    // 2) spacing per side
    return sides.map(side => {
      let sp = 1;
      if (fits(side, fs, 3)) sp = 3;
      else sp = search(v => fits(side, fs, v), 1, 3, 14);
      sp = Math.floor(sp * 100) / 100;
      fits(side, fs, sp);
      const cols = side.querySelector('.cols');
      const gap = parseFloat(getComputedStyle(cols).columnGap) || 0;
      const cw = (cols.clientWidth - 2 * gap) / 3;
      const shrunk = [];
      cols.querySelectorAll('mjx-container > svg').forEach(svg => {
        const old = svg.style.maxWidth;
        svg.style.maxWidth = 'none';
        const w = svg.getBoundingClientRect().width;
        svg.style.maxWidth = old;
        const box = svg.closest('.b');
        const avail = box ? box.clientWidth - 6 : cw;
        if (w > avail * 0.985) {
          const par = svg.closest('p, td, th') || svg.parentElement;
          shrunk.push({ ratio: +(avail / w).toFixed(2), text: (par.textContent || '').trim().slice(0, 60) });
        }
      });
      return { fs, sp, shrunk };
    });
  }, FS_MAX);
  console.log(JSON.stringify(out));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
