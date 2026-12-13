// Les galères du city ép. 16 : « Le faux chaud » — Yanis écrit « chaud » dans le groupe… vu à 18h59
const CROWD = Array.from({length: 10}, (_, i) => { const r = rnd(1300 + i*11); return {id: i + 1, x: -7 + r()*14, z: 14 + r()*13, ph: r()*6.28}; });
function fans(t){ return CROWD.map(c => ({id: c.id, x: c.x + Math.sin(t*1.1 + c.ph)*.3, z: c.z, mode: 'idle', look: c.x < 0 ? 1 : -1, mood: ['laugh', 'talk', 'smile', 'surprised'][c.id % 4]})); }
// les 9 qui jouent quand même (4 contre 5)
const JOUEURS = Array.from({length: 9}, (_, i) => { const r = rnd(400 + i*7); return {id: 20 + i, x: -6 + r()*12, z: 11 + r()*12, ph: r()*6.28, sp: .7 + r()*.6}; });
function match(t){ return JOUEURS.map(j => ({id: j.id, x: cl(j.x + Math.sin(t*j.sp + j.ph)*2.2, -7.8, 7.8), z: cl(j.z + Math.cos(t*j.sp*.7 + j.ph)*1.4, 9, 27), mode: 'run', look: Math.sign(Math.cos(t*j.sp + j.ph)) || 1, mood: ['angry', 'talk', 'surprised'][j.id % 3]})); }
const YA = {topType: 'sweat', top: '#374151', pants: '#6b7280'};
function yanis(o){ return who('yanis', Object.assign({}, YA, o)); }
// le salon de Yanis (décor hors terrain) : fenêtre sur les immeubles la nuit, canapé, télé qui éclaire
function salon(t){ const g = X.createLinearGradient(0, 0, 0, 1350); g.addColorStop(0, '#1e1b4b'); g.addColorStop(1, '#312e81'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  rr(90, 230, 520, 560, 10, '#0b1026'); X.fillStyle = '#f8fafc'; X.beginPath(); X.arc(510, 320, 40, 0, 7); X.fill();
  for (let b = 0; b < 4; b++){ const bx = 110 + b*125, bh = 260 + (b % 2)*120; rr(bx, 790 - bh, 105, bh, 4, '#1f2937'); for (let r = 0; r < 7; r++) for (let c = 0; c < 3; c++){ const on = rnd(b*50 + r*7 + c)() > .55; X.fillStyle = on ? '#fbbf24' : '#111827'; X.fillRect(bx + 12 + c*30, 790 - bh + 18 + r*34, 18, 20); } }
  X.strokeStyle = '#e5e7eb'; X.lineWidth = 16; X.strokeRect(90, 230, 520, 560); X.lineWidth = 8; X.beginPath(); X.moveTo(350, 230); X.lineTo(350, 790); X.stroke();
  rr(700, 280, 280, 380, 8, '#f8fafc'); rr(716, 296, 248, 348, 4, '#16a34a'); X.fillStyle = '#fff'; X.font = '400 70px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('CITY', 840, 420); X.fillText('LIFE ⚽', 840, 510);
  X.fillStyle = '#3f2a1d'; X.fillRect(0, 1350, W, 570); X.fillStyle = 'rgba(255,255,255,.05)'; for (let x = 0; x < W; x += 140) X.fillRect(x, 1350, 6, 570);
  rr(60, 980, 960, 210, 60, '#7c2d12'); rr(40, 1120, 1000, 260, 50, '#9a3412'); rr(10, 1050, 120, 330, 50, '#7c2d12'); rr(950, 1050, 120, 330, 50, '#7c2d12');
  const tv = .25 + .1*Math.sin(t*9)*Math.sin(t*3.1); X.fillStyle = `rgba(96,165,250,${tv})`; X.fillRect(0, 0, W, H); }
// le sac à dos qui fait le gardien
function sac(x, y, s, t){ X.save(); X.translate(x, y); X.scale(s, s); X.rotate(.03*Math.sin(t*2));
  X.fillStyle = 'rgba(0,0,0,.35)'; X.beginPath(); X.ellipse(0, 190, 150, 26, 0, 0, 7); X.fill();
  rr(-120, -150, 240, 330, 70, '#dc2626'); rr(-90, 40, 180, 120, 34, '#b91c1c'); X.strokeStyle = '#7f1d1d'; X.lineWidth = 10; X.beginPath(); X.arc(0, -150, 60, Math.PI, 0); X.stroke();
  X.strokeStyle = '#fca5a5'; X.lineWidth = 6; X.beginPath(); X.moveTo(-80, 40); X.lineTo(80, 40); X.stroke(); rr(-24, 60, 48, 14, 7, '#fde68a'); rr(-120, -40, 240, 18, 6, '#111827');
  el(-40, -70, 18, 22, '#fff'); el(40, -70, 18, 22, '#fff'); el(-36, -66, 8, 10, '#111'); el(44, -66, 8, 10, '#111'); X.restore(); }
// le groupe dans un vrai téléphone
function chat(u, t, x, y, s, M, titre){ X.save(); X.translate(x, y); X.scale(s, s);
  rr(-290, -560, 580, 1120, 70, '#0b0f19'); X.lineWidth = 6; X.strokeStyle = '#475569'; X.beginPath(); X.roundRect(-290, -560, 580, 1120, 70); X.stroke();
  rr(-262, -532, 524, 1064, 52, '#111827'); rr(-262, -532, 524, 130, 0, '#1f2937'); rr(-60, -522, 120, 26, 13, '#0b0f19');
  X.fillStyle = '#fff'; X.font = '800 30px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('Les potes du city ⚽', 0, -450); X.fillStyle = '#94a3b8'; X.font = '500 22px Inter'; X.fillText(titre, 0, -418);
  let yy = -360; for (const [t0, n, m, side, big] of M){ if (u < t0) break; const k = ease(cl((u - t0)/.18, 0, 1));
    if (n === 'VU'){ X.save(); X.globalAlpha = k; X.fillStyle = '#ef4444'; X.font = '800 30px Inter'; X.textAlign = 'right'; X.fillText(m, 240, yy + 6); X.restore(); yy += 60; continue; }
    X.font = big ? '900 40px Inter' : '600 28px Inter'; const w = Math.min(460, X.measureText(m).width + 44), bx = side ? 240 - w : -240, h = big ? 112 : 96;
    X.save(); X.globalAlpha = k; X.translate(0, (1 - k)*30); rr(bx, yy, w, h, 26, side ? '#16a34a' : '#334155'); X.fillStyle = side ? '#dcfce7' : '#facc15'; X.font = '800 20px Inter'; X.textAlign = 'left'; X.fillText(n, bx + 22, yy + 26);
    X.fillStyle = '#fff'; X.font = big ? '900 40px Inter' : '600 28px Inter'; X.fillText(m, bx + 22, yy + (big ? 74 : 64)); X.restore(); yy += h + 22; }
  X.restore(); }
const M1 = [[.05, 'Karim', 'Match 19h au city, qui est chaud ? ⚽', 1], [1.38, 'Yanis', 'chaud 🔥', 0], [1.78, 'Yanis', 'chaud', 0], [2.26, 'Yanis', 'ARCHI CHAUD 🔥🔥🔥', 0, 1]];
const M2 = [[0, 'Yanis', 'ARCHI CHAUD 🔥🔥🔥', 0, 1], [.1, 'Karim', 'on est au city, t\'es où ? 👀', 1], [.4, 'Rayan', 'il manque que toi frère', 1], [1.2, 'VU', 'Vu à 18:59 ✓✓', 1], [2.2, 'Karim', '???', 1]];
const SCENES = {
  // accroche : Yanis dans son canapé, téléphone en main, tout content
  hook: (u, t) => { salon(t); toon(540, 1700 - 8.75*96, 96, yanis({mood: u < 1.2 ? 'content' : 'rire', look: 0, arms: {l: 'down', r: 'phone'}}), t); },
  // dans le groupe : chaud, chaud, archi chaud
  groupe: (u, t) => { salon(t); X.fillStyle = 'rgba(5,8,20,.55)'; X.fillRect(0, 0, W, H); chat(u, t, 540, 1010, 1, M1, '6 membres · en ligne'); },
  // 19h… vu à 18h59
  vu: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.6)'; X.fillRect(0, 0, W, H);
    const sh = u > 2.6 ? Math.sin(t*70)*7 : 0; chat(u, t, 540 + sh, 1010, 1, M2, 'Yanis : vu à 18:59');
    X.save(); X.fillStyle = '#0f172a'; X.beginPath(); X.roundRect(330, 150, 420, 130, 30); X.fill(); X.fillStyle = '#facc15'; X.font = '400 96px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🕖 19:00', 540, 218); X.restore(); },
  // au city : 4 contre 5… et le gardien, c'est un sac à dos
  city: (u, t) => { CAM = {x: Math.sin(u*.4)*.6, y: 1.9, z: 4.8, pit: .05, f: 1350, cy: 1060}; drawScene(t, match(t).concat(fans(t).filter(f => f.z > 22)));
    const k = ease(cl((u - 2.6)/.5, 0, 1)); if (u > 2.6) sac(300, 1460 - (1 - k)*80, .9*k + .01, t);
    if (u > 1.9 && u < 3.4){ const ph = (t/1.4) % 1; const p = P(-1 + ph*3, .4 + Math.sin(ph*Math.PI), 9); if (p) soccer(p[0], p[1], 30, t*7); } },
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H); holdHand(SK.brun, '#374151'); phoneKey(); },
  // Yanis zarma… plus d'excuse : il se lève du canapé
  excuse: (u, t) => { salon(t); toon(540, 1700 - 8.75*96, 96, yanis({mood: u < .9 ? 'surpris' : 'rire', arms: u < .9 ? {l: 'shrug', r: 'phone'} : {l: 'up', r: 'up'}}), t);
    if (u < 1.2){ X.save(); X.globalAlpha = 1 - cl((u - .9)/.3, 0, 1); rr(170, 220, 740, 150, 34, 'rgba(15,23,42,.95)'); X.fillStyle = '#22c55e'; X.font = '800 30px Inter'; X.textAlign = 'left'; X.fillText('FOOTZONE · maintenant', 210, 270);
      X.fillStyle = '#fff'; X.font = '800 36px Inter'; X.fillText('🔥 6 joueurs chauds à Lyon ce soir', 210, 325); X.restore(); } },
  // et cette fois il arrive au city
  arrive: (u, t) => { CAM = {x: 0, y: 1.6, z: 5.2, pit: .03, f: 1450, cy: 1040}; const a = walkTo([-6, 13], [-1.3, 12.6], 0, 1.3, u);
    drawScene(t, fans(t).filter(f => f.z > 18)); toonW(1.5, 13.2, who('rayan', {mood: 'rire', look: -1, arms: {l: 'up', r: 'down'}}), t); toonW(.2, 14.2, who('karim', {topType: 'sweat', pants: '#1f2937', mood: 'surpris', look: -1}), t);
    toonW(a.x, a.z, yanis({mood: 'content', walk: a.walking, look: 1, arms: a.walking ? undefined : {l: 'up', r: 'down'}}), t); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : la bulle « chaud 🔥 » barrée d'un « VU À 18:59 »
const DATA_END = { card: (t) => {
  CAM = {x: 0, y: 6.5, z: -2, pit: .24, f: 1150, cy: 1050}; drawScene(t + 40, []); const e = ease(cl(t/.4, 0, 1)); X.fillStyle = `rgba(6,10,34,${.66*e})`; X.fillRect(0, 0, W, H);
  const s = ease(cl((t - .1)/.35, 0, 1)); X.save(); X.globalAlpha = s; X.translate(540, 360); X.scale(.8 + .2*s, .8 + .2*s); rr(-330, -110, 660, 200, 50, '#334155'); X.fillStyle = '#facc15'; X.font = '800 34px Inter'; X.textAlign = 'left'; X.fillText('Yanis', -290, -60);
    X.fillStyle = '#fff'; X.font = '900 78px Inter'; X.fillText('chaud 🔥🔥🔥', -290, 30); X.restore();
  const k2 = ease(cl((t - .4)/.3, 0, 1)); if (k2 > 0){ X.save(); X.translate(560, 470); X.rotate(-.14); X.scale(1 + 1.5*(1 - k2), 1 + 1.5*(1 - k2)); X.globalAlpha = k2; X.strokeStyle = '#ef4444'; X.lineWidth = 12; X.beginPath(); X.roundRect(-250, -60, 500, 120, 24); X.stroke();
    X.fillStyle = '#ef4444'; X.font = '400 78px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('VU À 18:59', 0, 4); X.restore(); }
  aText('TAGUE LE FAUX CHAUD 👇', 540, 690, 86, '#ffffff', cl((t - .6)/.3, 0, 1)); aText('DE TON GROUPE', 540, 790, 62, '#facc15', cl((t - .7)/.3, 0, 1));
  const k = ease(cl((t - .8)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 75*k, 1030 - 160*k, 150*k, 160*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1)/.35, 0, 1); const lw = 640, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1050, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1240, '#16a34a', '#fff', cl((t - 1.2)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1345, '#facc15', '#111', cl((t - 1.35)/.3, 0, 1));
  badgeAt('🎬 ÉP. 17 BIENTÔT 👀', 1700, cl((t - 1.6)/.3, 0, 1)); } };
