// Reachability checker: replays many jump/vine/mushroom attempts with the game's real physics.
window.analyze = function (def, opts = {}) {
  const c = window.__cq, T = 48;
  c.startLevel(0);
  const LV = c.parseLevel(def); c.setLV(LV);
  LV.snakes.length = 0; LV.cats.length = 0; LV.monkeys.length = 0; LV.plants.length = 0;
  const P = c.P, I = c.input, G = c.game;
  const tile = (col, r) => (col < 0 || col >= LV.w) ? '#' : (r < 0 || r >= LV.h) ? ' ' : LV.grid[r][col];
  const support = ch => ch === '#' || ch === '-';
  const standable = (col, r) => { const t = tile(col, r); return t !== '#' && t !== '~' && t !== '^' && support(tile(col, r + 1)); };
  const seen = new Set(), queue = [], fruitHit = new Set(), stoneHit = new Set(), cpHit = new Set();
  let goal = false, sims = 0;
  const add = (col, r) => { const k = col + ',' + r; if (!seen.has(k) && standable(col, r)) { seen.add(k); queue.push([col, r]); } };
  const sc = Math.floor(LV.start.x / T), sr = Math.floor(LV.start.y / T) - 1;
  add(sc, sr);
  // Pickups drift toward Juno (magnet), so remember where they started.
  const home = [...LV.fruit, ...LV.stones].map(o => [o, o.x, o.y]);
  const resetWorld = () => {
    for (const [o, x, y] of home) { o.x = x; o.y = y; o.pulled = false; o.pullT = 0; }
    for (const v of LV.vines) { v.theta = 0; v.omega = 0; }
    for (const f of LV.fruit) f.taken = false; for (const s of LV.stones) s.taken = false; for (const k of LV.checkpoints) k.active = false;
    c.nuts.length = 0; c.knives.length = 0;
  };
  function sim(col, r, off, dir, vx0, hold, air, vine) {
    sims++;
    resetWorld();
    P.x = col * T + T / 2 - P.w / 2 + off; P.y = (r + 1) * T - P.h; P.vx = vx0; P.vy = 0; P.grounded = true; P.coyote = 0.1; P.buffer = 0;
    P.vine = null; P.lastVine = null; P.grabCool = 0; P.hearts = 3; P.inv = 0; P.slideOff = 0; P.throwBuf = 0; P.jumpCut = true; P.px = P.x; P.py = P.y;
    G.state = 'play';
    for (const k in I) I[k] = k === 'mag' ? null : false;
    let grabbed = 0, vineT = 0, landed = null, airT = 0, released = 0;
    for (let f = 0; f < 260; f++) {
      // inputs
      if (P.vine) {
        vineT++;
        I.left = vine.pump < 0; I.right = vine.pump > 0; I.up = vineT < vine.climb; I.down = false; I.jump = false;
        if (vineT === vine.release) { c.pressJump(); I.jump = true; }
      } else {
        if (vineT) { vineT = 0; released++; airT = 0; }
        const d = released ? vine.after : (f === 0 && !hold ? dir : (air === 'hold' ? dir : air === 'stop' ? (f < 18 ? dir : 0) : air === 'none' ? 0 : (f < 22 ? dir : -dir)));
        I.left = d < 0; I.right = d > 0; I.up = I.down = false;
        if (!released) { if (f === 0 && hold) { c.pressJump(); I.jump = true; } I.jump = hold && f < hold; }
        else I.jump = vineT === 0 && airT < 12;
        airT++;
      }
      const wasVine = !!P.vine;
      c.step(1 / 60);
      if (!wasVine && P.vine) grabbed++;
      if (P.hearts < 3) break;
      if (G.state === 'win') { goal = true; G.state = 'play'; break; }
      if (P.grounded && f > 1 && !P.vine) { landed = [Math.floor((P.x + P.w / 2) / T), Math.round((P.y + P.h) / T) - 1]; break; }
    }
    LV.fruit.forEach((x, i) => x.taken && fruitHit.add(i));
    LV.stones.forEach((x, i) => x.taken && stoneHit.add(i));
    LV.checkpoints.forEach((x, i) => x.active && cpHit.add(i));
    if (landed && P.hearts === 3) add(landed[0], landed[1]);
    return grabbed;
  }
  const t0 = performance.now();
  const VINE = [];
  for (const pump of [1, -1, 0]) for (const release of [8, 18, 28, 40, 55, 75, 100]) for (const climb of [0, 30, 70]) for (const after of [1, -1]) VINE.push({ pump, release, climb, after });
  const NOVINE = { pump: 0, release: 99999, climb: 0, after: 0 };
  while (queue.length) {
    const [col, r] = queue.shift();
    // walk along flat ground
    add(col - 1, r); add(col + 1, r);
    for (const off of [-20, 0, 20]) for (const dir of [1, -1, 0]) for (const vx0 of dir ? [0, dir * 370] : [0])
      for (const hold of [0, 5, 10, 16, 60]) for (const air of (dir ? ['hold', 'stop', 'none', 'rev'] : ['hold', 'n1', 'n2'])) {
        if (!dir && hold === 0) continue;
        if (!dir && air !== 'hold') {
          // straight-up jump then drift either way
          const dd = air === 'n1' ? 1 : -1;
          const g = sim(col, r, off, 0, 0, hold, 'drift', NOVINE);
          continue;
        }
        const g = sim(col, r, off, dir, vx0, hold, air, NOVINE);
        if (g) for (const v of VINE) sim(col, r, off, dir, vx0, hold, air, v);
      }
  }
  // Report
  const map = def.rows.map(row => row.split(''));
  for (const k of seen) { const [col, r] = k.split(',').map(Number); if (map[r] && map[r][col] === ' ') map[r][col] = '.'; }
  return {
    ms: Math.round(performance.now() - t0), sims, tiles: seen.size, goal,
    stones: `${stoneHit.size}/${LV.stones.length}`, missingStones: LV.stones.map((s, i) => stoneHit.has(i) ? null : [Math.floor(s.x / T), Math.floor(s.y / T)]).filter(Boolean),
    fruit: `${fruitHit.size}/${LV.fruit.length}`, missingFruit: LV.fruit.map((s, i) => fruitHit.has(i) ? null : [Math.floor(s.x / T), Math.floor(s.y / T)]).filter(Boolean),
    checkpoints: `${cpHit.size}/${LV.checkpoints.length}`,
    map: map.map(r => r.join('')),
  };
};
