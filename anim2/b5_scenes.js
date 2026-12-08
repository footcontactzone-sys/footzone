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
  echauffement: (u, t) => { CAM = {x: 22.4, y: 1.2, z: 26.6, pit: .01, f: 1350, cy: 1010}; drawScene(t, []);
    const ph = Math.floor(u*1.4) % 3, kick = ph === 2 ? Math.abs(Math.sin(u*6))*.8 : 0;
    toonW(22.4, 30.2, who('karim', {mood: 'colere', kick, arms: ph === 0 ? {l: 'up', r: 'up'} : ph === 1 ? {l: 'hip', r: 'hip'} : {l: 'down', r: 'down'}}), t);
    const fl = P(22.2, .05, 30.2), fr = P(22.7, .05, 30.2); if (u < 3) { sparkle(fl[0] - 30, fl[1] - 20, t, 1.2); sparkle(fr[0] + 30, fr[1] - 30, t + .3, .9); } },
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
