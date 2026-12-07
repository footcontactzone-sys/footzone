/* Moteur d'animation FootZone — scène city de nuit en 3D projetée (canvas 2D), persos à identité stable.
   Monde : x à droite, y en haut, z vers le fond (mètres). Terrain : x -8..8, z 4..28. Entrée (portail) en x=-8, z=24. */
const W = 1080, H = 1920;
const cv = document.getElementById('c'); cv.width = W; cv.height = H; const X = cv.getContext('2d');
const rnd = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const cl = (v, a, b) => Math.max(a, Math.min(b, v)), lerp = (a, b, k) => a + (b - a)*k, ease = k => k < .5 ? 2*k*k : 1 - Math.pow(-2*k + 2, 2)/2;
let CAM = {x: 0, y: 3.2, z: -4, pit: .12, f: 1150, cy: 1150};
function P(x, y, z){ const dx = x - CAM.x, dy = y - CAM.y, dz = z - CAM.z, c = Math.cos(CAM.pit), s = Math.sin(CAM.pit);
  const yy = dy*c + dz*s, zz = dz*c - dy*s; if (zz < .1) return null; return [W/2 + CAM.f*dx/zz, CAM.cy - CAM.f*yy/zz, CAM.f/zz]; }
function poly(pts, fill, stroke, lw){ const q = pts.map(p => P(...p)); if (q.some(v => !v)) return; X.beginPath(); q.forEach((p, i) => i ? X.lineTo(p[0], p[1]) : X.moveTo(p[0], p[1])); X.closePath();
  if (fill){ X.fillStyle = fill; X.fill(); } if (stroke){ X.strokeStyle = stroke; X.lineWidth = lw || 2; X.stroke(); } }
function line3(a, b, col, w, n){ n = n ?? Math.ceil(Math.hypot(b[0]-a[0], b[1]-a[1], b[2]-a[2])/1.5); if (n > 1){ for (let i = 0; i < n; i++) line3(a.map((v, j) => v + (b[j]-v)*i/n), a.map((v, j) => v + (b[j]-v)*(i+1)/n), col, w, 1); return; }
  const p = P(...a), q = P(...b); if (!p || !q) return; X.strokeStyle = col; X.lineWidth = w*(p[2] + q[2])/2; X.lineCap = 'round'; X.beginPath(); X.moveTo(p[0], p[1]); X.lineTo(q[0], q[1]); X.stroke(); }

/* ---------- décor (généré une fois, graine fixe) ---------- */
const R = rnd(7), BLD = [], TREES = [], CARS = [], STARS = [];
for (let x = -46; x < 46;){ const w = 7 + R()*7, h = 12 + R()*20, z = 40 + R()*8; BLD.push({x, w, h, z, col: ['#e8d9b8', '#d9d4cc', '#cfc6b4', '#eeeae2', '#c9b79a', '#bfc3c9'][Math.floor(R()*6)],
  win: Array.from({length: 200}, () => R() < .42), bal: R() < .5}); x += w + .6; }
for (let i = 0; i < 16; i++) TREES.push({x: -40 + i*5.4 + R()*2, z: 33 + R()*3, r: 1.6 + R()*.8});
for (let i = 0; i < 5; i++) CARS.push({x: -30 + i*13 + R()*4, z: 31, col: ['#e5e7eb', '#1f2937', '#9ca3af', '#b91c1c', '#e5e7eb'][i]});
for (let i = 0; i < 90; i++) STARS.push([R()*W, R()*700, .6 + R()*1.6]);
function sky(t){ const g = X.createLinearGradient(0, 0, 0, H*.6); g.addColorStop(0, '#0b1030'); g.addColorStop(1, '#2a1f4d'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  STARS.forEach(([x, y, r], i) => { X.fillStyle = `rgba(255,255,255,${.4 + .4*Math.sin(t*2 + i)})`; X.fillRect(x, y, r, r); });
  X.fillStyle = '#fef3c7'; X.beginPath(); X.arc(170, 300, 46, 0, 7); X.fill(); X.fillStyle = 'rgba(42,31,77,.9)'; X.beginPath(); X.arc(190, 290, 40, 0, 7); X.fill();
  for (let i = 0; i < 9; i++){ const bx = ((i*173 + t*(45 + i % 3*12)) % (W + 300)) - 150, by = 380 + (i*67) % 260 + 14*Math.sin(t*1.3 + i), f = Math.sin(t*9 + i*1.7), s = 9 + i % 3*3;
    X.strokeStyle = 'rgba(20,20,40,.85)'; X.lineWidth = 3; X.lineCap = 'round'; X.beginPath(); X.moveTo(bx - s, by - f*s*.6); X.quadraticCurveTo(bx - s*.4, by - s*.25, bx, by); X.quadraticCurveTo(bx + s*.4, by - s*.25, bx + s, by - f*s*.6); X.stroke(); }
  for (let i = 0; i < 4; i++){ const cx = ((i*330 + t*14) % (W + 400)) - 200, cy = 420 + i*70; X.fillStyle = 'rgba(120,110,170,.18)'; X.beginPath(); X.ellipse(cx, cy, 160, 26, 0, 0, 7); X.fill(); } }
function shade(hex, k){ const n = parseInt(hex.slice(1), 16); const f = v => Math.max(0, Math.min(255, Math.round(v*k))); return '#' + [n >> 16, (n >> 8) & 255, n & 255].map(v => f(v).toString(16).padStart(2, '0')).join(''); }
function buildings(){ const L = BLD.slice().sort((a, b) => Math.abs(b.x + b.w/2 - CAM.x) - Math.abs(a.x + a.w/2 - CAM.x));
  for (const b of L){ const z = b.z, d = 9, x0 = b.x, x1 = b.x + b.w;
    if (CAM.x < x0) poly([[x0, 0, z], [x0, 0, z + d], [x0, b.h, z + d], [x0, b.h, z]], shade(b.col, .72));
    if (CAM.x > x1) poly([[x1, 0, z], [x1, 0, z + d], [x1, b.h, z + d], [x1, b.h, z]], shade(b.col, .72));
    if (CAM.y > b.h) poly([[x0, b.h, z], [x1, b.h, z], [x1, b.h, z + d], [x0, b.h, z + d]], shade(b.col, .6));
    poly([[x0, 0, z], [x1, 0, z], [x1, b.h, z], [x0, b.h, z]], b.col);
    poly([[x0 - .2, b.h, z - .05], [x1 + .2, b.h, z - .05], [x1 + .2, b.h + .45, z - .05], [x0 - .2, b.h + .45, z - .05]], shade(b.col, .55));
    poly([[x0, 0, z - .02], [x1, 0, z - .02], [x1, 1.2, z - .02], [x0, 1.2, z - .02]], shade(b.col, .8));
    let k = 0; for (let y = 2.2; y < b.h - 1.6; y += 3) for (let x = x0 + .9; x < x1 - 1.2; x += 2.1){ const on = b.win[k++ % 200];
      poly([[x - .08, y - .08, z - .02], [x + 1.18, y - .08, z - .02], [x + 1.18, y + 1.58, z - .02], [x - .08, y + 1.58, z - .02]], shade(b.col, .78));
      poly([[x, y, z - .03], [x + 1.1, y, z - .03], [x + 1.1, y + 1.5, z - .03], [x, y + 1.5, z - .03]], on ? '#fcd34d' : '#334155');
      if (on) poly([[x, y + 1.1, z - .04], [x + 1.1, y + 1.1, z - .04], [x + 1.1, y + 1.5, z - .04], [x, y + 1.5, z - .04]], '#f59e0b');
      if (b.bal && y > 4){ poly([[x - .25, y - .15, z - .5], [x + 1.35, y - .15, z - .5], [x + 1.35, y - .05, z - .5], [x - .25, y - .05, z - .5]], shade(b.col, .5)); for (let q = 0; q <= 4; q++) line3([x - .25 + q*.4, y - .1, z - .5], [x - .25 + q*.4, y + .55, z - .5], shade(b.col, .45), .03, 1); line3([x - .25, y + .55, z - .5], [x + 1.35, y + .55, z - .5], shade(b.col, .45), .05, 1); } } } }
function street(t){ poly([[-60, 0, 30], [60, 0, 30], [60, 0, 34], [-60, 0, 34]], '#3f4350');
  for (const tr of TREES){ const p = P(tr.x, 2.4, tr.z); if (!p) continue; line3([tr.x, 0, tr.z], [tr.x, 2, tr.z], '#5b3b23', .35); X.fillStyle = '#2f7d46'; X.beginPath(); X.arc(p[0], p[1], tr.r*p[2], 0, 7); X.fill(); X.fillStyle = '#3d9a58'; X.beginPath(); X.arc(p[0] - .4*p[2], p[1] - .4*p[2], tr.r*.6*p[2], 0, 7); X.fill(); }
  for (let x = -40; x <= 40; x += 10){ line3([x, 0, 30.2], [x, 5, 30.2], '#4b5563', .12); const p = P(x, 5, 30.2); if (p){ X.fillStyle = '#fef9c3'; X.beginPath(); X.arc(p[0], p[1], .25*p[2], 0, 7); X.fill(); const g = X.createRadialGradient(p[0], p[1], 0, p[0], p[1], 2.5*p[2]); g.addColorStop(0, 'rgba(254,249,195,.45)'); g.addColorStop(1, 'rgba(254,249,195,0)'); X.fillStyle = g; X.fillRect(p[0] - 2.5*p[2], p[1] - 2.5*p[2], 5*p[2], 5*p[2]); } }
  // snack du city
  poly([[-14, 0, 31.5], [-7, 0, 31.5], [-7, 3.6, 31.5], [-14, 3.6, 31.5]], '#f5e6c8'); poly([[-13.4, .2, 31.4], [-7.6, .2, 31.4], [-7.6, 2.4, 31.4], [-13.4, 2.4, 31.4]], '#fde68a');
  for (let i = 0; i < 10; i++) poly([[-14 + i*.7, 2.45, 31.0], [-13.3 + i*.7, 2.45, 31.0], [-13.3 + i*.7, 2.75, 31.3], [-14 + i*.7, 2.75, 31.3]], i % 2 ? '#fff' : '#dc2626'); poly([[-14, 2.8, 31.3], [-7, 2.8, 31.3], [-7, 3.55, 31.3], [-14, 3.55, 31.3]], '#1f2937'); const s = P(-10.5, 3.17, 31.25); if (s){ X.fillStyle = '#facc15'; X.font = `900 ${.55*s[2]}px Inter`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('SNACK DU CITY', s[0], s[1]); }
  // graffiti sur le mur
  poly([[6, 0, 31.4], [14, 0, 31.4], [14, 2.6, 31.4], [6, 2.6, 31.4]], '#6b7280'); const g = P(10, 1.3, 31.3); if (g){ X.save(); X.translate(g[0], g[1]); X.rotate(-.06); X.font = `900 ${1.1*g[2]}px Inter`; X.textAlign = 'center'; X.textBaseline = 'middle';
    X.lineWidth = .12*g[2]; X.strokeStyle = '#111'; X.strokeText('LYON', 0, 0); X.fillStyle = '#22c55e'; X.fillText('LYON', 0, 0); X.restore(); }
  // arrêt de bus + voitures
  poly([[18, 0, 31.2], [21, 0, 31.2], [21, 2.5, 31.2], [18, 2.5, 31.2]], 'rgba(147,197,253,.35)', '#9ca3af', 2); poly([[17.8, 2.5, 31.1], [21.2, 2.5, 31.1], [21.2, 2.7, 31.1], [17.8, 2.7, 31.1]], '#374151'); line3([22, 0, 30.8], [22, 2.9, 30.8], '#9ca3af', .07); const bs = P(22, 3.1, 30.8); if (bs){ X.fillStyle = '#dc2626'; X.beginPath(); X.arc(bs[0], bs[1], .35*bs[2], 0, 7); X.fill(); X.fillStyle = '#fff'; X.font = `900 ${.3*bs[2]}px Inter`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('C17', bs[0], bs[1]); }
  for (const c of CARS){ poly([[c.x, .3, c.z], [c.x + 4, .3, c.z], [c.x + 4, 1.1, c.z], [c.x, 1.1, c.z]], c.col); poly([[c.x + .8, 1.1, c.z], [c.x + 3.1, 1.1, c.z], [c.x + 2.7, 1.7, c.z], [c.x + 1.2, 1.7, c.z]], c.col);
    for (const wx of [.8, 3.2]){ const w = P(c.x + wx, .3, c.z); if (w){ X.fillStyle = '#111'; X.beginPath(); X.arc(w[0], w[1], .35*w[2], 0, 7); X.fill(); } } } }
function pitch(){ const z0 = CAM.z + .6; poly([[-60, 0, z0], [60, 0, z0], [60, 0, 30], [-60, 0, 30]], '#1c2a22');
  poly([[-9, 0, Math.max(3, z0)], [9, 0, Math.max(3, z0)], [9, 0, 29], [-9, 0, 29]], '#1f8a4c');
  for (let i = 0; i < 13; i++) if (i % 2 && 5 + i*2 > z0) poly([[-9, 0, 3 + i*2], [9, 0, 3 + i*2], [9, 0, 5 + i*2], [-9, 0, 5 + i*2]], '#22964f');
  const L = '#e5f5ea', zl = Math.max(4, z0); line3([-8, 0, zl], [-8, 0, 28], L, .06); line3([8, 0, zl], [8, 0, 28], L, .06); line3([-8, 0, 28], [8, 0, 28], L, .06); if (zl === 4) line3([-8, 0, 4], [8, 0, 4], L, .06);
  line3([-8, 0, 16], [8, 0, 16], L, .06); const C = []; for (let a = 0; a <= 6.3; a += .2) C.push([2.6*Math.cos(a), 0, 16 + 2.6*Math.sin(a)]); poly(C, null, L, 3);
  for (const zg of [4, 28]){ line3([-1.6, 0, zg], [-1.6, 1.4, zg], '#fff', .09); line3([1.6, 0, zg], [1.6, 1.4, zg], '#fff', .09); line3([-1.6, 1.4, zg], [1.6, 1.4, zg], '#fff', .09); } }
let DARK = 0;
function fence(back){ // grillage : derrière (z=29) dessiné avant les joueurs, côtés ensuite
  const col = 'rgba(160,200,180,.35)';
  if (back){ for (let x = -9; x <= 9; x += 1.5) line3([x, 0, 29], [x, 3.5, 29], col, .05); line3([-9, 3.5, 29], [9, 3.5, 29], '#7c9c8c', .08); return; }
  for (const sx of [-9, 9]) for (let z = Math.ceil(CAM.z + 2); z <= 29; z += 2){ if (sx === -9 && z >= 22 && z <= 25) continue; line3([sx, 0, z], [sx, 3.5, z], col, .05); }
  for (const sx of [-9, 9]) line3([sx, 3.5, 3], [sx, 3.5, 29], '#7c9c8c', .08);
  for (const [x, z] of [[-9, 6], [9, 6], [-9, 27], [9, 27]]){ line3([x, 0, z], [x, 7, z], '#4b5563', .14); const p = P(x, 7, z); if (p && !DARK){ const g = X.createRadialGradient(p[0], p[1], 0, p[0], p[1], 4*p[2]); g.addColorStop(0, 'rgba(255,250,220,.9)'); g.addColorStop(1, 'rgba(255,250,220,0)'); X.fillStyle = g; X.fillRect(p[0] - 4*p[2], p[1] - 4*p[2], 8*p[2], 8*p[2]); } } }

/* ---------- persos : identité STABLE par id (jamais dérivée de la position) ---------- */
const SKIN = ['#8d5524', '#c68642', '#f1c27d', '#5a3825', '#e0ac69', '#3b2219', '#ffdbac', '#a0662f'];
const HAIR = ['short', 'afro', 'buzz', 'twists', 'curly', 'cap', 'fade', 'pony'];
const ID = Array.from({length: 24}, (_, i) => { const r = rnd(100 + i*13); return {skin: SKIN[(i*5 + 3) % 8], hair: HAIR[(i*3 + 1) % 8], hc: ['#111', '#2b1a10', '#3b2416', '#111', '#5a3a1e'][i % 5],
  team: i % 2 ? '#3b82f6' : '#22c55e', num: 2 + (i*7) % 17, mood: ['smile', 'talk', 'serious', 'laugh', 'surprised', 'angry'][(i*5) % 6], h: 1.68 + r()*.18, wide: .92 + r()*.16}; });
function person(id, x, z, t, o = {}){
  const I0 = ID[id % ID.length], I = o.street ? Object.assign({}, I0, {team: ['#374151', '#7c2d12', '#1e3a8a', '#4d7c0f'][id % 4], num: '', short: '#4b5563'}) : I0, p = P(x, 0, z); if (!p) return; const s = p[2]*I.h/1.75, mode = o.mode || 'idle';
  const ph = (o.phase ?? t*(mode === 'run' ? 2.6 : 1.8))*Math.PI*2, sw = mode === 'walk' ? .45 : mode === 'run' ? .8 : 0;
  const bob = mode === 'idle' ? .012*Math.sin(t*2 + id) : Math.abs(Math.sin(ph))*.04*(mode === 'run' ? 1.6 : 1);
  const kick = o.kick || 0; X.save(); X.translate(p[0] + (o.dx || 0)*s, p[1] - bob*s); X.scale(s*I.wide, s);
  X.fillStyle = 'rgba(0,0,0,.28)'; X.beginPath(); X.ellipse(0, 0, .34, .07, 0, 0, 7); X.fill();
  X.lineCap = 'round';
  const seg = (x0, y0, x1, y1, w, c) => { X.strokeStyle = c; X.lineWidth = w; X.beginPath(); X.moveTo(x0, y0); X.lineTo(x1, y1); X.stroke(); };
  const leg = (side, a, lift) => { X.save(); X.translate(side*.1, -.9); X.rotate(a); X.scale(1, 1 - .45*lift);
    if (I.short){ seg(0, .02, 0, .84, .15, I.short); } else { seg(0, .3, 0, .62, .1, I.skin); seg(0, .6, 0, .84, .115, I.team); seg(0, .02, 0, .3, .16, '#141414'); }
    X.fillStyle = '#f8fafc'; X.beginPath(); X.ellipse(.03, .9, .1, .055, 0, 0, 7); X.fill(); X.fillStyle = '#111'; X.fillRect(-.07, .9, .2, .02); X.restore(); };
  const side = Math.abs(o.look || 0) > .5, sn = Math.sin(ph);
  if (side){ leg(-1, sw*sn, 0); leg(1, -sw*sn, kick); }
  else { leg(-1, .06*sn, Math.max(0, sn)*sw*.7); leg(1, .06*sn, Math.max(kick, Math.max(0, -sn)*sw*.7)); }
  const arm = (side, a) => { X.save(); X.translate(side*.19, -1.38); X.rotate(a); seg(0, 0, 0, .2, .13, I.team); if (I.short) seg(0, .18, 0, .46, .11, I.team); else seg(0, .18, 0, .5, .085, I.skin); X.fillStyle = I.skin; X.beginPath(); X.arc(0, .54, .055, 0, 7); X.fill(); X.restore(); };
  const armA = o.wave ? -2.4 + .3*Math.sin(t*9) : o.shrug ? -.5 - .2*Math.sin(t*4) : sw*.8*Math.sin(ph + Math.PI);
  arm(-1, -armA*.9 + .12); arm(1, (o.wave ? armA : -armA) - .12);
  X.fillStyle = I.team; X.beginPath(); X.moveTo(-.25, -1.42); X.quadraticCurveTo(0, -1.52, .25, -1.42); X.lineTo(.21, -.86); X.lineTo(-.21, -.86); X.closePath(); X.fill(); X.fillStyle = 'rgba(0,0,0,.18)'; X.fillRect(-.22, -.92, .44, .07);
  X.fillStyle = '#fff'; X.font = '900 .2px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(I.num, 0, -1.18);
  X.fillStyle = I.skin; X.fillRect(-.05, -1.56, .1, .1);
  const hx = o.look || 0; X.save(); X.translate(hx*.03, -1.66);
  hairBack(I); X.fillStyle = I.skin; X.beginPath(); X.ellipse(0, 0, .13, .15, 0, 0, 7); X.fill();
  X.beginPath(); X.ellipse(-.13, .01, .025, .04, 0, 0, 7); X.ellipse(.13, .01, .025, .04, 0, 0, 7); X.fill();
  face(I, o.mood || I.mood, t, hx); hairFront(I); X.restore(); X.restore(); }
function hairBack(I){ X.fillStyle = I.hc; if (I.hair === 'afro'){ X.beginPath(); X.arc(0, -.05, .2, 0, 7); X.fill(); } if (I.hair === 'pony'){ X.beginPath(); X.ellipse(.12, .02, .05, .13, .3, 0, 7); X.fill(); }
  if (I.hair === 'twists') for (let i = -3; i <= 3; i++){ X.fillRect(i*.045 - .015, -.12, .03, .22); } }
function hairFront(I){ X.fillStyle = I.hc; const h = I.hair;
  if (h === 'short' || h === 'curly' || h === 'pony'){ X.beginPath(); X.ellipse(0, -.08, .14, .09, 0, Math.PI, 0); X.fill(); if (h === 'curly') for (let i = -2; i <= 2; i++){ X.beginPath(); X.arc(i*.05, -.14, .035, 0, 7); X.fill(); } }
  if (h === 'buzz'){ X.globalAlpha = .7; X.beginPath(); X.ellipse(0, -.07, .135, .085, 0, Math.PI, 0); X.fill(); X.globalAlpha = 1; }
  if (h === 'fade'){ X.beginPath(); X.ellipse(0, -.1, .13, .08, 0, Math.PI, 0); X.fill(); X.fillRect(-.12, -.11, .24, .04); }
  if (h === 'twists'){ X.beginPath(); X.ellipse(0, -.09, .14, .09, 0, Math.PI, 0); X.fill(); }
  if (h === 'cap'){ X.fillStyle = '#111827'; X.beginPath(); X.ellipse(0, -.08, .145, .1, 0, Math.PI, 0); X.fill(); X.fillRect(-.02, -.09, .22, .035); } }
function face(I, mood, t, hx){ const e = hx*.02, blink = (t*1.3 + I.num) % 4 < .08; X.fillStyle = '#111';
  for (const sx of [-.05, .05]){ if (blink) X.fillRect(sx - .02 + e, .0, .04, .008); else { X.fillStyle = '#fff'; X.beginPath(); X.ellipse(sx + e, .005, .022, .018, 0, 0, 7); X.fill(); X.fillStyle = '#111'; X.beginPath(); X.arc(sx + e*1.4, .006, .011, 0, 7); X.fill(); } }
  X.strokeStyle = '#1a1210'; X.lineWidth = .014; X.lineCap = 'round'; const br = mood === 'angry' ? .02 : mood === 'surprised' ? -.015 : 0;
  for (const sx of [-1, 1]){ X.beginPath(); X.moveTo(sx*.075 + e, -.035 - br*sx*-1 + (mood === 'angry' ? 0 : 0)); X.lineTo(sx*.025 + e, -.04 + (mood === 'angry' ? .015 : mood === 'surprised' ? -.012 : 0)); X.stroke(); }
  X.lineWidth = .014; X.beginPath(); const talk = mood === 'talk' ? Math.abs(Math.sin(t*11))*.03 : 0;
  if (mood === 'smile'){ X.arc(e, .045, .04, .2, Math.PI - .2); X.stroke(); }
  else if (mood === 'laugh'){ X.fillStyle = '#5b1d1d'; X.arc(e, .05, .045, 0, Math.PI); X.fill(); }
  else if (mood === 'surprised'){ X.fillStyle = '#5b1d1d'; X.ellipse(e, .075, .022, .03, 0, 0, 7); X.fill(); }
  else if (mood === 'angry'){ X.arc(e, .1, .035, Math.PI + .4, -.4); X.stroke(); }
  else if (talk){ X.fillStyle = '#5b1d1d'; X.ellipse(e, .075, .03, .008 + talk, 0, 0, 7); X.fill(); }
  else { X.moveTo(-.03 + e, .075); X.lineTo(.03 + e, .075); X.stroke(); } }
function soccer(cx, cy, r, rot){ X.save(); X.translate(cx, cy); X.rotate(rot || 0);
  const g = X.createRadialGradient(-r*.35, -r*.4, r*.1, 0, 0, r); g.addColorStop(0, '#ffffff'); g.addColorStop(1, '#d4d8de'); X.fillStyle = g; X.beginPath(); X.arc(0, 0, r, 0, 7); X.fill();
  X.save(); X.beginPath(); X.arc(0, 0, r, 0, 7); X.clip(); X.fillStyle = '#111827';
  const pent = (x, y, s, a) => { X.beginPath(); for (let i = 0; i < 5; i++){ const b = a + i*1.2566 - 1.5708; X.lineTo(x + Math.cos(b)*s, y + Math.sin(b)*s); } X.closePath(); X.fill(); };
  pent(0, 0, r*.34, 0); X.strokeStyle = 'rgba(55,65,81,.7)'; X.lineWidth = Math.max(1, r*.045);
  for (let i = 0; i < 5; i++){ const b = i*1.2566 - 1.5708; const vx = Math.cos(b)*r*.34, vy = Math.sin(b)*r*.34; X.beginPath(); X.moveTo(vx, vy); X.lineTo(Math.cos(b)*r*.72, Math.sin(b)*r*.72); X.stroke();
    const c = b + .6283; pent(Math.cos(c)*r*1.02, Math.sin(c)*r*1.02, r*.36, c + 3.1416); }
  X.restore(); X.strokeStyle = 'rgba(0,0,0,.25)'; X.lineWidth = Math.max(1, r*.04); X.beginPath(); X.arc(0, 0, r, 0, 7); X.stroke(); X.restore(); }
function ball(x, y, z, t){ const p = P(x, y, z), g = P(x, 0, z); if (!p) return; const r = .11*p[2];
  if (g){ X.fillStyle = 'rgba(0,0,0,.3)'; X.beginPath(); X.ellipse(g[0], g[1], r*1.1, r*.3, 0, 0, 7); X.fill(); }
  soccer(p[0], p[1] - r, r, t*6); }

/* ---------- jongle synchronisée : le pied monte quand le ballon descend sur lui ---------- */
function juggler(id, x, z, t, period = .75){ const ph = (t/period) % 1, kick = ph < .2 ? Math.sin(Math.PI*ph/.2) : 0;
  person(id, x, z, t, {mode: 'idle', kick, mood: 'smile'}); ball(x + .2, .42 + .9*Math.sin(Math.PI*ph), z - .35, t); }
/* ---------- marche depuis le portail vers une place, face caméra à l'arrivée ---------- */
const GATE = [-8.6, 23.5];
function arrival(id, tx, tz, t, t0, dur = 3.4){ const k = cl((t - t0)/dur, 0, 1); if (t < t0) return null;
  const e = ease(k), x = lerp(GATE[0], tx, e), z = lerp(GATE[1], tz, e); return {id, x, z, mode: k < 1 ? 'walk' : 'idle', phase: (t - t0)*1.7, look: k < 1 ? Math.sign(tx - GATE[0]) : 0}; }
function drawScene(t, actors, extra){ X.setTransform(1, 0, 0, 1, 0, 0); sky(t); buildings(); street(t); pitch(); fence(true);
  actors.filter(Boolean).sort((a, b) => b.z - a.z).forEach(a => a.juggle ? juggler(a.id, a.x, a.z, t) : person(a.id, a.x, a.z, t, a)); fence(false); if (DARK){ X.fillStyle = `rgba(2,4,16,${.62*DARK})`; X.fillRect(0, 0, W, H); } if (extra) extra(t); }

/* ---------- affiche de fin animée (une config différente par vidéo) ---------- */
function pin(x, y, r, col){ X.fillStyle = col; X.beginPath(); X.arc(x, y, r, Math.PI, 0); X.quadraticCurveTo(x + r, y + r*.9, x, y + r*2); X.quadraticCurveTo(x - r, y + r*.9, x - r, y); X.fill();
  X.fillStyle = '#0b1a12'; X.beginPath(); X.arc(x, y, r*.55, 0, 7); X.fill(); X.fillStyle = '#fff'; X.beginPath(); X.arc(x, y, r*.38, 0, 7); X.fill(); X.fillStyle = '#111'; for (let i = 0; i < 5; i++){ const a = i*1.257 - 1.57; X.beginPath(); X.arc(x + Math.cos(a)*r*.22, y + Math.sin(a)*r*.22, r*.08, 0, 7); X.fill(); } }
function txt(s, x, y, size, col, w = 900, al = 1){ X.save(); X.globalAlpha = al; X.font = `${w} ${size}px Inter`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.lineJoin = 'round'; X.lineWidth = size*.16; X.strokeStyle = 'rgba(0,0,0,.85)'; X.strokeText(s, x, y); X.fillStyle = col; X.fillText(s, x, y); X.restore(); }
function endCard(t, E){ const k = cl(t/.6, 0, 1), e = ease(k);
  CAM = Object.assign({x: 0, y: 2.4, z: 4.6, pit: .07, f: 1250, cy: 1180}, E.cam || {}); CAM.z += t*.25;
  drawScene(t, E.actors(t));
  X.fillStyle = `rgba(5,10,25,${.45*e})`; X.fillRect(0, 0, W, H);
  const y0 = E.y || 520, s = .6 + .4*e;
  X.save(); X.translate(540, y0 - 210); X.scale(s, s); pin(0, -40, 70, E.acc || '#22c55e'); X.restore();
  X.save(); X.globalAlpha = e; X.font = '900 150px Inter'; X.textAlign = 'left'; X.textBaseline = 'middle'; const w1 = X.measureText('FOOT').width, w2 = X.measureText('ZONE').width, x0 = 540 - (w1 + w2)/2;
  X.lineWidth = 22; X.strokeStyle = '#000'; X.lineJoin = 'round'; X.strokeText('FOOT', x0, y0); X.strokeText('ZONE', x0 + w1, y0); X.fillStyle = '#fff'; X.fillText('FOOT', x0, y0); X.fillStyle = E.acc || '#22c55e'; X.fillText('ZONE', x0 + w1, y0); X.restore();
  txt(E.l1, 540, y0 + 125, 58, '#ffffff', 900, cl((t - .5)/.4, 0, 1));
  txt(E.l2, 540, y0 + 205, 50, E.acc2 || '#facc15', 900, cl((t - .9)/.4, 0, 1));
  txt('footzone.app · lien en commentaire épinglé', 540, y0 + 290, 36, '#d1fae5', 800, cl((t - 1.3)/.4, 0, 1)); }

/* ---------- fin façon « Galères du city ép. 14 » ---------- */
function pill(s, cx, y, size, bg, fg, al = 1){ X.save(); X.globalAlpha = al; X.font = `900 ${size}px Inter`; const w = X.measureText(s).width + size*1.4, h = size*1.7;
  X.fillStyle = bg; X.beginPath(); X.roundRect(cx - w/2, y - h/2, w, h, h/2); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, cx, y + 2); X.restore(); }
function anton(s, x, y, size, col, al = 1){ X.save(); X.globalAlpha = al; X.font = `400 ${size}px Anton`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.lineJoin = 'round'; X.lineWidth = size*.18; X.strokeStyle = '#000'; X.strokeText(s, x, y); X.fillStyle = col; X.fillText(s, x, y); X.restore(); }
function endEp(t, E){ CAM = Object.assign({x: 0, y: 3.2, z: 3.4, pit: .13, f: 1150, cy: 1260}, E.cam || {}); drawScene(t, E.actors ? E.actors(t) : []);
  const e = ease(cl(t/.5, 0, 1)); X.fillStyle = `rgba(6,8,30,${.35*e})`; X.fillRect(0, 0, W, H);
  anton(E.l1, 540, 300, 92, '#ffffff', e); anton(E.l2, 540, 400, 80, '#facc15', cl((t - .3)/.4, 0, 1));
  X.save(); X.translate(540, 640); const s = .5 + .5*ease(cl((t - .4)/.5, 0, 1)); X.scale(s, s); pin(0, -40, 80, '#22c55e'); X.restore();
  X.save(); X.globalAlpha = cl((t - .6)/.4, 0, 1); X.font = '400 170px Anton'; X.textAlign = 'left'; X.textBaseline = 'middle'; const w1 = X.measureText('FOOT').width, w2 = X.measureText('ZONE').width, x0 = 540 - (w1 + w2)/2;
  X.lineWidth = 24; X.strokeStyle = '#000'; X.lineJoin = 'round'; X.strokeText('FOOT', x0, 820); X.strokeText('ZONE', x0 + w1, 820); X.fillStyle = '#fff'; X.fillText('FOOT', x0, 820); X.fillStyle = '#22c55e'; X.fillText('ZONE', x0 + w1, 820); X.restore();
  pill('FOOTZONE.APP', 540, 960, 46, '#16a34a', '#fff', cl((t - .9)/.3, 0, 1)); pill('LIEN EN COMMENTAIRE ÉPINGLÉ ↓', 540, 1060, 36, '#facc15', '#111', cl((t - 1.1)/.3, 0, 1));
  txt("L'appli vient de sortir : sois parmi les premiers", 540, 1145, 34, '#fff', 800, cl((t - 1.3)/.3, 0, 1));
  pill(E.next, 540, 1700, 44, 'rgba(30,27,75,.92)', '#fff', cl((t - 1.6)/.3, 0, 1)); }
