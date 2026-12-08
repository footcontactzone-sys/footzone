// Blindé 5 : Karim arrive au city... blindé. Tout fabriqué (décor 3D + persos détaillés)
const CROWD = Array.from({length: 23}, (_, i) => { const r = rnd(500 + i*7); return {id: i + 1, x: -7.5 + r()*15, z: 6 + r()*21, ph: r()*6.28, sp: .6 + r()*.9, ax: 1.5 + r()*3, az: .8 + r()*2}; });
function crowdActors(t, dz = 0){ return CROWD.map(c => { const x = cl(c.x + Math.sin(t*c.sp + c.ph)*c.ax, -8.3, 8.3), z = cl(c.z + Math.cos(t*c.sp*.8 + c.ph)*c.az + dz, 4, 28.5);
  return {id: c.id, x, z, mode: 'run', look: Math.sign(Math.cos(t*c.sp + c.ph)) || 1, mood: ['laugh', 'angry', 'talk', 'surprised'][c.id % 4]}; }); }
// file d'attente sur le côté du terrain (ils attendent leur tour)
function queueActors(n = 6){ return Array.from({length: n}, (_, i) => ({id: 30 + i, x: 8.6 - (i % 2)*.4, z: 10 + i*1.4, mood: i % 3 ? 'serious' : 'angry', look: -1})); }
function stars(x, y, t, n = 5, r = 70){ for (let i = 0; i < n; i++){ const a = t*5 + i*6.28/n, sx = x + Math.cos(a)*r, sy = y + Math.sin(a)*r*.35; X.save(); X.translate(sx, sy); X.rotate(t*4 + i); X.fillStyle = '#facc15'; X.beginPath();
  for (let k = 0; k < 10; k++){ const rr_ = k % 2 ? 9 : 22, aa = k*Math.PI/5; X.lineTo(Math.cos(aa)*rr_, Math.sin(aa)*rr_); } X.closePath(); X.fill(); X.restore(); } }
function flash(x, y, k){ if (k <= 0) return; X.save(); X.globalAlpha = k; const g = X.createRadialGradient(x, y, 0, x, y, 420); g.addColorStop(0, 'rgba(255,255,255,.95)'); g.addColorStop(1, 'rgba(255,255,255,0)'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  X.strokeStyle = '#fff'; X.lineWidth = 12*k; X.beginPath(); X.arc(x, y, 80 + (1 - k)*500, 0, 7); X.stroke(); X.restore(); }
function sparkle(x, y, t, s = 1){ X.save(); X.globalAlpha = .5 + .5*Math.sin(t*12); X.fillStyle = '#fff'; X.translate(x, y); X.scale(s, s); X.beginPath(); X.moveTo(0, -26); X.lineTo(5, -5); X.lineTo(26, 0); X.lineTo(5, 5); X.lineTo(0, 26); X.lineTo(-5, 5); X.lineTo(-26, 0); X.lineTo(-5, -5); X.closePath(); X.fill(); X.restore(); }
function clock(u, total){ const h = Math.min(2, u/total*2); X.save(); X.fillStyle = 'rgba(15,23,42,.92)'; X.beginPath(); X.roundRect(700, 300, 320, 120, 24); X.fill(); X.strokeStyle = '#facc15'; X.lineWidth = 4; X.stroke();
  X.fillStyle = '#facc15'; X.font = '900 64px Anton, Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; const m = Math.floor(h*60); X.fillText(`${Math.floor(m/60)}h${String(m % 60).padStart(2, '0')}`, 860, 362); X.restore(); }
// tête qui prend le ballon : position écran de la tête de Karim posé en (x, z)
function headScreen(x, z){ const p = P(x, 1.75, z); return [p[0], p[1]]; }
const SCENES = {
  // accroche : on commence par la fin, il prend le ballon en pleine tête au milieu d'un city blindé
  hook: (u, t) => { CAM = {x: 0, y: 1.45, z: 6.6, pit: .03, f: 1500, cy: 1020}; const hit = 2.25;
    drawScene(t, crowdActors(t).filter(a => a.z > 11));
    const K = who('karim', {mood: u < hit ? 'surpris' : 'colere', arms: u < hit ? {l: 'down', r: 'down'} : {l: 'shrug', r: 'shrug'}}); toonW(0, 10, K, t);
    const [hx, hy] = headScreen(0, 10), k = cl(u/hit, 0, 1);
    if (u < hit) soccer(hx + 40*(1 - k), hy - 900*(1 - k)*(1 - k) - 60, 70, u*10);
    else { const v = u - hit; soccer(hx + 260*v, hy - 60 - 700*v + 900*v*v, 70, u*14); flash(hx, hy - 60, 1 - v/.35); stars(hx, hy - 120, t); } },
  // Karim sort de chez lui, fier comme un Ballon d'or
  sortie: (u, t) => { const w = walkTo([13.6, 30.4], [17.2, 30.4], .2, 5.8, u); CAM = {x: w.x + .2, y: 1.25, z: 26.4, pit: .01, f: 1300, cy: 1000}; drawScene(t, []);
    toonW(w.x, w.z, who('karim', {mood: 'content', walk: w.walking, look: w.walking ? 1 : 0, arms: !w.walking ? {l: 'hip', r: 'up'} : undefined}), t); },
  // crampons cirés, chaussettes au menton, échauffement de Ligue des champions
  echauffement: (u, t) => { CAM = {x: 22.4, y: 1.2, z: 26.6, pit: .01, f: 1350, cy: 1010}; drawScene(t, []); let o;
    if (u < 1.8){ const j = Math.abs(Math.sin(u*Math.PI*2.4)); o = {spread: .28*j, arms: {l: -.2 - 2.7*j, r: -.2 - 2.7*j}, bob: -.45*j, mood: 'content'}; }
    else if (u < 3.6){ const c = Math.sin((u - 1.8)*Math.PI*3.2); o = {kick: Math.max(0, c)*.95, kickL: Math.max(0, -c)*.95, arms: {l: -1.2*Math.max(0, c) - .2, r: -1.2*Math.max(0, -c) - .2}, bob: -.18*Math.abs(c), mood: 'colere'}; }
    else { const r = (u - 3.6)*7; o = {spread: .32, arms: {l: -(r % 6.28), r: -((r + 3.14) % 6.28)}, bob: .25, mood: 'colere'}; }
    toonW(22.4, 30.2, who('karim', o), t);
    const fl = P(22.2, .05, 30.2), fr = P(22.7, .05, 30.2); if (u < 1.8) { sparkle(fl[0] - 30, fl[1] - 20, t, 1.2); sparkle(fr[0] + 30, fr[1] - 30, t + .3, .9); } },
  // arrivée au portail... le terrain est blindé
  arrivee: (u, t) => { const bm = 1.2, z = cl((u - bm)/.25, 0, 1), sh = u > bm && u < bm + .4 ? (bm + .4 - u)*.6 : 0;
    CAM = {x: -8.6 + Math.sin(t*60)*sh, y: 1.6 + z*.8, z: 19.5 - z*3, pit: .02 + z*.05, f: 1200 + z*150, cy: 1000}; drawScene(t, crowdActors(t));
    toonW(-8.6, 22.6, who('karim', {mood: u < bm ? 'content' : 'surpris', look: 1, arms: u < bm ? {l: 'down', r: 'down'} : {l: 'shrug', r: 'shrug'}}), t); },
  // 23 gars pour 10 places + la file d'attente
  foule: (u, t) => { CAM = {x: -2 + u*.5, y: 7.5, z: -3, pit: .26, f: 1150, cy: 1050}; drawScene(t, crowdActors(t).concat(queueActors(6)), () => {}); },
  // deux heures d'attente sur le côté
  attente: (u, t) => { CAM = {x: 8.2, y: 1.4, z: 7.0, pit: .02, f: 1300, cy: 1010}; const nightK = cl(u/3, 0, 1); drawScene(t, crowdActors(t).filter(a => a.z > 12));
    X.fillStyle = `rgba(10,8,40,${.3*nightK})`; X.fillRect(0, 0, W, H);
    toonW(8.4, 10.2, who('karim', {mood: u < 1.6 ? 'triste' : 'colere', look: -1, arms: {l: 'hip', r: 'hip'}}), t); clock(u, 3.0); },
  // le seul ballon touché : de la tête, sans faire exprès
  tete: (u, t) => { CAM = {x: 1.0, y: 1.45, z: 5.6, pit: .03, f: 1300, cy: 1030}; drawScene(t, crowdActors(t).filter(a => a.z > 12)); const hit = 1.2;
    toonW(.6, 10, who('karim', {mood: u < hit ? 'neutre' : u < 2.2 ? 'surpris' : 'triste', look: u < hit ? 1 : 0, arms: u < hit ? {l: 'down', r: 'down'} : {l: 'shrug', r: 'shrug'}}), t);
    const [hx, hy] = headScreen(.6, 10), k = cl(u/hit, 0, 1);
    if (u < hit) soccer(hx - 700*(1 - k), hy - 60 - 300*Math.sin(Math.PI*k)*(1 - k), 66, u*12);
    else { const v = u - hit; soccer(hx - 200*v, hy - 60 - 900*v + 1100*v*v, 66, u*14); flash(hx, hy - 60, 1 - v/.35); stars(hx, hy - 120, t); } },
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H); holdHand(SK.clair, '#f0812f'); phoneKey(); },
  // le city vide trouvé sur FootZone : Karim enfin tranquille
  fin: (u, t) => { CAM = {x: 0, y: 1.7, z: 6.0 + u*.2, pit: .04, f: 1250, cy: 1060}; drawScene(t, [{id: 7, x: -5, z: 20, mode: 'run', look: 1, mood: 'laugh'}, {id: 9, x: 4.5, z: 22, mode: 'idle', mood: 'smile'}]);
    const ph = (t/.7) % 1, kick = ph < .2 ? Math.sin(Math.PI*ph/.2) : 0; toonW(0, 11, who('karim', {mood: 'rire', kick: kick*.5}), t);
    const fp = P(.3, .4 + 1.0*Math.sin(Math.PI*ph), 10.6); soccer(fp[0], fp[1], 44, t*6); },
};

/* ---------- vrais lieux cités par Mehdi (plans en 2D détaillés) ---------- */
function floorShadow(x, y, w){ X.fillStyle = 'rgba(0,0,0,.35)'; X.beginPath(); X.ellipse(x, y, w, w*.18, 0, 0, 7); X.fill(); }
function nightTint(a = .25){ X.fillStyle = `rgba(10,12,40,${a})`; X.fillRect(0, 0, W, H); }
// Bâtiment C : façade, porte vitrée, interphone, plaque « BÂT. C », lampe
function setBatC(t, z){ X.save(); X.translate(540, 960); X.scale(z, z); X.translate(-540, -960);
  X.fillStyle = '#d9cfbf'; X.fillRect(-200, 0, 1480, 1500); X.fillStyle = '#cbbfad'; for (let y = 0; y < 1500; y += 120) X.fillRect(-200, y, 1480, 6);
  for (const wx of [-60, 820]) for (let wy = 120; wy < 900; wy += 260){ X.fillStyle = '#1e293b'; X.fillRect(wx, wy, 240, 170); X.fillStyle = (wx + wy) % 3 ? '#fbbf24' : '#334155'; X.fillRect(wx + 12, wy + 12, 216, 146); X.fillStyle = '#94a3b8'; X.fillRect(wx - 10, wy + 170, 260, 14); }
  X.fillStyle = '#475569'; X.fillRect(300, 560, 480, 940); X.fillStyle = '#0f172a'; X.fillRect(325, 600, 430, 900);
  const g = X.createLinearGradient(330, 600, 750, 1400); g.addColorStop(0, 'rgba(148,197,255,.35)'); g.addColorStop(1, 'rgba(30,41,59,.2)'); X.fillStyle = g; X.fillRect(335, 610, 200, 880); X.fillRect(545, 610, 200, 880);
  X.fillStyle = '#94a3b8'; X.fillRect(528, 610, 24, 880); X.fillRect(505, 1000, 12, 90); X.fillRect(563, 1000, 12, 90);
  X.fillStyle = '#1d4ed8'; X.beginPath(); X.roundRect(340, 380, 400, 150, 18); X.fill(); X.strokeStyle = '#fff'; X.lineWidth = 6; X.stroke(); X.fillStyle = '#fff'; X.font = '900 104px Anton, Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('BÂT. C', 540, 458);
  X.fillStyle = '#64748b'; X.beginPath(); X.roundRect(800, 900, 70, 150, 10); X.fill(); for (let i = 0; i < 6; i++){ X.fillStyle = '#cbd5e1'; X.fillRect(815, 920 + i*20, 40, 10); }
  const lg = X.createRadialGradient(540, 380, 5, 540, 380, 380); lg.addColorStop(0, `rgba(255,236,170,${.55 + .1*Math.sin(t*20)})`); lg.addColorStop(1, 'rgba(255,236,170,0)'); X.fillStyle = lg; X.fillRect(0, 0, 1080, 1200); X.fillStyle = '#fde68a'; X.beginPath(); X.roundRect(500, 360, 80, 30, 10); X.fill();
  X.fillStyle = '#6b7280'; X.fillRect(-200, 1490, 1480, 500); X.fillStyle = '#4b5563'; for (let x = -200; x < 1280; x += 160) X.fillRect(x, 1490, 6, 500); X.restore(); }
// Cage d'escalier : carrelage, marches, rampe, néon qui grésille, tag
function setStairs(t){ X.fillStyle = '#9ca3af'; X.fillRect(0, 0, W, H); X.fillStyle = '#b8bec8'; for (let y = 0; y < 1100; y += 70) for (let x = (y/70 % 2)*45; x < W; x += 90) X.fillRect(x, y, 86, 66);
  X.fillStyle = '#6b21a8'; X.font = '900 110px Anton, Inter'; X.save(); X.translate(780, 420); X.rotate(-.15); X.fillText('BAT C', 0, 0); X.restore(); X.fillStyle = '#ef4444'; X.font = '900 60px Anton, Inter'; X.fillText('LYON 8E', 120, 300);
  const on = Math.sin(t*37) > -.85; X.fillStyle = on ? '#f8fafc' : '#94a3b8'; X.fillRect(380, 60, 320, 26); if (on){ const g = X.createRadialGradient(540, 80, 10, 540, 80, 700); g.addColorStop(0, 'rgba(255,255,255,.35)'); g.addColorStop(1, 'rgba(255,255,255,0)'); X.fillStyle = g; X.fillRect(0, 0, W, H); }
  for (let i = 0; i < 9; i++){ const x = -40 + i*140, y = 900 + i*110; X.fillStyle = '#6b7280'; X.fillRect(x, y, 1400, 110); X.fillStyle = '#4b5563'; X.fillRect(x, y, 1400, 16); X.fillStyle = '#d1d5db'; X.fillRect(x, y - 4, 1400, 6); }
  X.strokeStyle = '#1f2937'; X.lineWidth = 14; X.beginPath(); X.moveTo(-40, 700); X.lineTo(1120, 1980 - 380); X.stroke(); for (let i = 0; i < 9; i++){ X.lineWidth = 8; X.beginPath(); X.moveTo(-40 + i*140, 700 + i*110); X.lineTo(-40 + i*140, 900 + i*110); X.stroke(); } }
// Parking : bitume, lignes, voitures, lampadaire
function car(x, y, s, col){ X.save(); X.translate(x, y); X.scale(s, s); X.fillStyle = col; X.beginPath(); X.roundRect(-160, -70, 320, 70, 20); X.fill(); X.beginPath(); X.roundRect(-95, -120, 190, 60, 26); X.fill(); X.fillStyle = '#93c5fd'; X.fillRect(-80, -110, 75, 42); X.fillRect(5, -110, 75, 42);
  X.fillStyle = '#111'; X.beginPath(); X.arc(-95, 0, 32, 0, 7); X.arc(95, 0, 32, 0, 7); X.fill(); X.fillStyle = '#9ca3af'; X.beginPath(); X.arc(-95, 0, 14, 0, 7); X.arc(95, 0, 14, 0, 7); X.fill(); X.fillStyle = '#fde68a'; X.fillRect(140, -55, 18, 14); X.restore(); }
function setParking(t){ const g = X.createLinearGradient(0, 0, 0, 900); g.addColorStop(0, '#0b1026'); g.addColorStop(1, '#2a2350'); X.fillStyle = g; X.fillRect(0, 0, W, 900); sky(t);
  X.fillStyle = '#1e293b'; X.fillRect(0, 520, W, 400); for (let i = 0; i < 12; i++){ X.fillStyle = (i*7) % 3 ? '#fbbf24' : '#334155'; X.fillRect(30 + i*90, 560 + (i % 3)*90, 50, 60); }
  X.fillStyle = '#374151'; X.fillRect(0, 900, W, 1020); X.strokeStyle = '#f8fafc'; X.lineWidth = 8; for (let i = -1; i < 8; i++){ X.beginPath(); X.moveTo(i*190, 900); X.lineTo(i*190 - 120, 1920); X.stroke(); }
  car(170, 1010, 1, '#b91c1c'); car(900, 1020, 1.05, '#1f2937'); X.fillStyle = '#4b5563'; X.fillRect(980, 380, 16, 640); X.fillStyle = '#fde68a'; X.beginPath(); X.ellipse(960, 380, 60, 16, 0, 0, 7); X.fill();
  const lg = X.createRadialGradient(960, 420, 10, 960, 700, 600); lg.addColorStop(0, 'rgba(255,230,150,.35)'); lg.addColorStop(1, 'rgba(255,230,150,0)'); X.fillStyle = lg; X.fillRect(0, 0, W, H); }
// faux Ballon d'or en plastique (il se casse)
function trophy(x, y, s, broken, v){ X.save(); X.translate(x, y); X.scale(s, s);
  X.fillStyle = '#92400e'; X.beginPath(); X.moveTo(-45, 120); X.lineTo(45, 120); X.lineTo(30, 70); X.lineTo(-30, 70); X.closePath(); X.fill(); X.fillStyle = '#b45309'; X.fillRect(-20, 40, 40, 34);
  const gold = (cx, cy, r, a0, a1) => { const g = X.createRadialGradient(cx - r*.3, cy - r*.35, 4, cx, cy, r); g.addColorStop(0, '#fff7cc'); g.addColorStop(.45, '#facc15'); g.addColorStop(1, '#a16207'); X.fillStyle = g; X.beginPath(); X.moveTo(cx, cy); X.arc(cx, cy, r, a0, a1); X.closePath(); X.fill(); };
  if (!broken){ gold(0, 0, 60, 0, 7); X.strokeStyle = '#a16207'; X.lineWidth = 4; for (let i = 0; i < 5; i++){ const a = i*1.257; X.beginPath(); X.moveTo(Math.cos(a)*22, Math.sin(a)*22); X.lineTo(Math.cos(a)*58, Math.sin(a)*58); X.stroke(); } }
  else { const d = v*260, g2 = 900*v*v; X.save(); X.translate(-30 - d*.6, g2 - d*.4); X.rotate(-v*5); gold(0, 0, 60, Math.PI/2, Math.PI*1.5); X.restore(); X.save(); X.translate(30 + d*.7, g2 - d*.5); X.rotate(v*6); gold(0, 0, 60, -Math.PI/2, Math.PI/2); X.restore();
    for (let i = 0; i < 9; i++){ const a = i*.7, r = d*(.6 + (i % 3)*.3); X.fillStyle = '#facc15'; X.fillRect(Math.cos(a)*r, Math.sin(a)*r*.6 + g2, 14, 9); }
    X.fillStyle = '#fff'; X.font = '800 30px Inter'; X.textAlign = 'center'; X.globalAlpha = Math.min(1, v*3); X.fillText('100 % PLASTIQUE', 0, -110 - d*.2); X.globalAlpha = 1; }
  X.restore(); }
// Karim dessiné en plan rapproché à l'écran (pieds au sol + ombre)
function karimScreen(x, feetY, s, opts, t){ floorShadow(x, feetY + 4, 2.2*s); toon(x, feetY - 8.75*s, s, who('karim', opts), t); }
Object.assign(SCENES, {
  batc: (u, t) => { setBatC(t, 1 + u*.04); nightTint(.18); karimScreen(700, 1760, 92, {mood: 'content', arms: {l: 'hip', r: u > .5 ? 'point' : 'hip'}, look: 0}, t); },
  escalier: (u, t) => { setStairs(t); const k = cl(u/1.55, 0, 1), x = 200 + k*520, fi = (x + 40)/140, st = Math.floor(fi), fr = fi - st, feet = 900 + st*110 + (fr > .7 ? (fr - .7)/.3*110 : 0) - 10*Math.abs(Math.sin(u*9));
    karimScreen(x, feet, 92, {mood: 'rire', walk: true, look: 1}, t); const bp = (u*3.2) % 1; const bx = x + 200, bs = Math.floor((bx + 40)/140); soccer(bx, 900 + bs*110 - 46 - 150*Math.sin(Math.PI*bp), 46, u*14); },
  parking: (u, t) => { setParking(t); const brk = 1.0, br = u > brk; nightTint(.12);
    karimScreen(540, 1640, 112, {mood: br ? 'surpris' : 'content', arms: {l: br ? 'shrug' : 'hip', r: br ? 'shrug' : -2.75}}, t);
    if (!br) trophy(540 + 2.9*112, 1640 - 8.75*112 - 1.7*112, 1.25, false, 0); else { trophy(540 + 2.4*112, 1640 - 8.75*112 - 1.4*112, 1.25, true, u - brk); flash(540 + 2.4*112, 1640 - 8.75*112 - 1.4*112, 1 - (u - brk)/.25); } },
});
SCENES.appli.appli = true;
// affiche de fin inédite : tampon « COMPLET » sur un city blindé, puis la solution FootZone
const DATA_END = { card: (t) => {
  CAM = {x: 0, y: 7.5, z: -3, pit: .26, f: 1150, cy: 1050}; drawScene(t + 40, crowdActors(t + 40)); const e = ease(cl(t/.4, 0, 1)); X.fillStyle = `rgba(6,8,30,${.62*e})`; X.fillRect(0, 0, W, H);
  const s = cl((t - .15)/.25, 0, 1), sc = 2.2 - 1.2*ease(s); X.save(); X.globalAlpha = s; X.translate(540, 330); X.rotate(-.14); X.scale(sc, sc);
  X.strokeStyle = '#ef4444'; X.lineWidth = 12; X.beginPath(); X.roundRect(-300, -85, 600, 170, 22); X.stroke(); X.fillStyle = '#ef4444'; X.font = '900 120px Anton, Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('COMPLET', 0, 8); X.restore();
  aText('TON CITY EST BLINDÉ ?', 540, 560, 74, '#ffffff', cl((t - .45)/.3, 0, 1)); aText('Y\'EN A UN VIDE À CÔTÉ', 540, 655, 74, '#facc15', cl((t - .6)/.3, 0, 1));
  const k = ease(cl((t - .8)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 85*k, 900 - 180*k, 170*k, 180*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1)/.35, 0, 1); const lw = 700, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 930, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1130, '#16a34a', '#fff', cl((t - 1.2)/.3, 0, 1)); p('LIEN EN COMMENTAIRE ÉPINGLÉ ↓', 1235, '#facc15', '#111', cl((t - 1.35)/.3, 0, 1));
  badgeAt('🏟️ BLINDÉ 6 BIENTÔT 👀', 1700, cl((t - 1.6)/.3, 0, 1)); } };
SCENES.sortie2 = (u, t) => SCENES.sortie(u + 2.0, t);
