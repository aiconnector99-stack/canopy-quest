// Checks every level can be finished: node tools/check-levels.js [levelIndex] [--map]  (needs Playwright)
// usage: node run.js [levelIndex|all]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 915, height: 412 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + path.join(__dirname, '..', 'index.html') + '');
  await p.addScriptTag({ path: path.join(__dirname, 'reachability.js') });
  // Mute: thousands of simulated pickups would otherwise each build WebAudio nodes.
  await p.evaluate(() => { const o = document.getElementById('optSound'); o.checked = false; o.dispatchEvent(new Event('change')); });
  await p.evaluate(() => document.getElementById('pause').classList.add('show'));
  const n = await p.evaluate(() => window.__cq.LEVELS.length);
  const which = process.argv[2] === undefined || process.argv[2] === 'all' ? [...Array(n).keys()] : [Number(process.argv[2])];
  for (const i of which) {
    const r = await p.evaluate(i => { window.__cq.play(0); document.getElementById('pause').classList.add('show'); return window.analyze(window.__cq.LEVELS[i]); }, i);
    const L = await p.evaluate(i => window.__cq.LEVELS[i].id + ' ' + window.__cq.LEVELS[i].name, i);
    console.log(`== ${L}: goal=${r.goal} stones=${r.stones} checkpoints=${r.checkpoints} fruit=${r.fruit} tiles=${r.tiles} sims=${r.sims} ${r.ms}ms`);
    if (r.missingStones.length) console.log('   missing stones (col,row):', JSON.stringify(r.missingStones));
    if (r.missingFruit.length) console.log('   missing fruit (col,row):', JSON.stringify(r.missingFruit));
    if (process.argv.includes('--map')) r.map.forEach((row, k) => console.log(String(k).padStart(2) + ' ' + row));
  }
  if (errs.length) console.log('ERRORS', errs);
  await b.close();
})();
