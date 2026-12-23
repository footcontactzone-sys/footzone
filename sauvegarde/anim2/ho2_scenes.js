// chrono : l'aiguille fait le tour et le temps s'écoule de 0 à 10 s, calé sur « dix secondes »
function chrono(cx, cy, r, p, u, a){ if (a <= 0) return; const sec = p*10, fin = p >= 1, pulse = fin ? 1 + .06*Math.sin((u - 2.7)*14)*Math.exp(-(u - 2.7)*3) : 1;
  X.save(); X.globalAlpha = a; X.translate(cx, cy); X.scale(pulse, pulse);
  rr(-22, -r - 46, 44, 34, 8, '#cbd5e1'); rr(-40, -r - 58, 80, 18, 9, '#94a3b8'); X.save(); X.rotate(.75); rr(-14, -r - 30, 28, 24, 6, '#94a3b8'); X.restore();
  X.fillStyle = '#0b1220'; X.beginPath(); X.arc(0, 0, r + 14, 0, 7); X.fill(); X.strokeStyle = '#e2e8f0'; X.lineWidth = 10; X.stroke();
  X.lineCap = 'round'; X.strokeStyle = 'rgba(34,197,94,.18)'; X.lineWidth = 22; X.beginPath(); X.arc(0, 0, r - 18, 0, 7); X.stroke();
  X.strokeStyle = fin ? '#facc15' : '#22c55e'; X.beginPath(); X.arc(0, 0, r - 18, -Math.PI/2, -Math.PI/2 + p*Math.PI*2); X.stroke();
  for (let i = 0; i < 10; i++){ const an = -Math.PI/2 + i*Math.PI/5; X.strokeStyle = i < sec ? '#ffffff' : '#475569'; X.lineWidth = 6; X.beginPath(); X.moveTo(Math.cos(an)*(r - 48), Math.sin(an)*(r - 48)); X.lineTo(Math.cos(an)*(r - 36), Math.sin(an)*(r - 36)); X.stroke(); }
  X.fillStyle = fin ? '#facc15' : '#ffffff'; X.font = `400 ${fin ? 64 : 66}px Anton`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(Math.floor(sec) + ' s', 0, 6);
  const an = -Math.PI/2 + p*Math.PI*2; X.strokeStyle = '#ef4444'; X.lineWidth = 7; X.beginPath(); X.moveTo(Math.cos(an)*(r - 62), Math.sin(an)*(r - 62)); X.lineTo(Math.cos(an)*(r - 4), Math.sin(an)*(r - 4)); X.stroke();
  X.fillStyle = '#ef4444'; X.beginPath(); X.arc(Math.cos(an)*(r - 4), Math.sin(an)*(r - 4), 9, 0, 7); X.fill(); X.restore();
  if (fin){ const b = ease(cl((u - 2.7)/.25, 0, 1)); X.save(); X.globalAlpha = a*b; rr(cx + r + 24, cy - 35, 200, 70, 35, '#16a34a'); X.fillStyle = '#fff'; X.font = '900 34px Inter, "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('DEDANS ✅', cx + r + 124, cy + 1); X.restore(); } }
// « Hommage officiel FootZone : à l'organisateur du groupe » — format éloge épique (réf. TikTok 21/12)
const KEV = who('rayan', {topType: 'sweat', top: '#1d4ed8', pants: '#111827', beard: 'bouc'});
const K = (o) => Object.assign({}, KEV, o);
function fondEclat(t, c1, c2){ const g = X.createRadialGradient(540, 900, 50, 540, 900, 1300); g.addColorStop(0, c1); g.addColorStop(1, c2); X.fillStyle = g; X.fillRect(0, 0, W, H);
  X.save(); X.translate(540, 900); X.rotate(t*.2); X.fillStyle = 'rgba(255,255,255,.07)'; for (let i = 0; i < 18; i++){ X.rotate(Math.PI/9); X.beginPath(); X.moveTo(0, 0); X.lineTo(-80, -1500); X.lineTo(80, -1500); X.closePath(); X.fill(); } X.restore(); }
function pillM(s, x, y, size, bg, fg, a = 1, rot = 0){ if (a <= 0) return; X.save(); X.globalAlpha = a; X.translate(x, y); X.rotate(rot); X.font = `400 ${size}px Anton, "Noto Color Emoji"`; const w = X.measureText(s).width + size*1.1, h = size*1.5;
  X.fillStyle = bg; X.beginPath(); X.roundRect(-w/2, -h/2, w, h, 14); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 0, size*.05); X.restore(); }
function trone(x, y){ X.fillStyle = '#a16207'; X.beginPath(); X.moveTo(x - 230, y); X.lineTo(x - 210, y - 860); X.quadraticCurveTo(x, y - 1040, x + 210, y - 860); X.lineTo(x + 230, y); X.closePath(); X.fill();
  X.fillStyle = '#facc15'; X.beginPath(); X.moveTo(x - 150, y - 40); X.lineTo(x - 180, y - 820); X.quadraticCurveTo(x, y - 980, x + 180, y - 820); X.lineTo(x + 150, y - 40); X.closePath(); X.fill();
  rr(x - 260, y - 260, 120, 260, 20, '#a16207'); rr(x + 140, y - 260, 120, 260, 20, '#a16207'); X.fillStyle = '#b91c1c'; X.fillRect(x - 150, y - 300, 300, 260);
  X.font = '90px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('👑', x, y - 960); }
function gateau(x, y, t){ rr(x - 300, y - 200, 600, 200, 30, '#f9a8d4'); rr(x - 300, y - 210, 600, 40, 20, '#fff'); rr(x - 230, y - 360, 460, 160, 26, '#fbcfe8'); rr(x - 230, y - 370, 460, 36, 18, '#fff');
  for (let i = 0; i < 5; i++){ const cx = x - 160 + i*80; rr(cx - 9, y - 450, 18, 80, 6, ['#60a5fa', '#facc15', '#f87171', '#4ade80', '#a78bfa'][i]); const fl = 1 + .15*Math.sin(t*20 + i*3);
    X.save(); X.translate(cx, y - 470); X.scale(1, fl); X.fillStyle = '#fde047'; X.beginPath(); X.ellipse(0, 0, 12, 24, 0, 0, 7); X.fill(); X.fillStyle = '#f97316'; X.beginPath(); X.ellipse(0, 6, 6, 12, 0, 0, 7); X.fill(); X.restore(); }
  X.fillStyle = '#7c2d12'; X.font = '400 54px Anton'; X.textAlign = 'center'; X.fillText('BRAVO KEVIN', x, y - 90); }
function portrait(x, y, nom, em, t, k){ X.save(); X.globalAlpha = k; rr(x - 150, y - 200, 300, 400, 10, '#78350f'); rr(x - 130, y - 180, 260, 300, 6, '#1e293b');
  X.fillStyle = '#334155'; X.beginPath(); X.arc(x, y - 60, 70, 0, 7); X.fill(); X.beginPath(); X.ellipse(x, y + 100, 110, 80, 0, Math.PI, 0); X.fill();
  X.font = '64px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('😭', x, y - 60);
  for (let i = 0; i < 3; i++){ const d = ((t*1.6 + i*.33) % 1); X.fillStyle = 'rgba(96,165,250,.9)'; X.beginPath(); X.ellipse(x + (i - 1)*30, y - 20 + d*120, 7, 11, 0, 0, 7); X.fill(); }
  rr(x - 130, y + 130, 260, 60, 6, '#fde68a'); X.fillStyle = '#111'; X.font = '400 40px Anton, "Noto Color Emoji"'; X.fillText(nom + ' ' + em, x, y + 162); X.restore(); }
function vestiaire(t){ const g = X.createLinearGradient(0, 0, 0, 1400); g.addColorStop(0, '#26323f'); g.addColorStop(1, '#3a4a58'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  X.fillStyle = 'rgba(255,255,255,.05)'; for (let y = 300; y < 1400; y += 70) X.fillRect(0, y, W, 3);
  rr(300, 300, 480, 26, 13, '#e0f2fe'); X.save(); X.shadowColor = '#bae6fd'; X.shadowBlur = 40; rr(300, 300, 480, 26, 13, '#f0f9ff'); X.restore();
  for (let i = 0; i < 6; i++){ const x = 20 + i*178; rr(x, 420, 165, 900, 8, ['#1e40af', '#1d4ed8'][i % 2]); rr(x + 8, 430, 149, 880, 6, 'rgba(0,0,0,.12)');
    for (let k = 0; k < 4; k++) rr(x + 50, 460 + k*14, 65, 6, 3, 'rgba(0,0,0,.35)'); rr(x + 130, 820, 14, 60, 6, '#cbd5e1'); rr(x + 60, 1180, 45, 32, 4, '#fde68a');
    X.fillStyle = '#111827'; X.font = '400 30px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(String(i + 7), x + 82, 1196); }
  [[200, '#16a34a', '#fff'], [560, '#dc2626', '#111'], [900, '#f8fafc', '#16a34a']].forEach(([x, c, n], i) => { const sw = Math.sin(t*1.5 + i)*.03; X.save(); X.translate(x, 560); X.rotate(sw);
    X.strokeStyle = '#94a3b8'; X.lineWidth = 6; X.beginPath(); X.moveTo(-40, 20); X.lineTo(0, 0); X.lineTo(40, 20); X.stroke();
    X.fillStyle = c; X.beginPath(); X.moveTo(-70, 20); X.lineTo(-115, 70); X.lineTo(-85, 105); X.lineTo(-62, 85); X.lineTo(-62, 260); X.lineTo(62, 260); X.lineTo(62, 85); X.lineTo(85, 105); X.lineTo(115, 70); X.lineTo(70, 20); X.lineTo(25, 20); X.quadraticCurveTo(0, 40, -25, 20); X.closePath(); X.fill();
    X.fillStyle = n; X.font = '400 90px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(String([10, 7, 9][i]), 0, 160); X.restore(); });
  rr(0, 1320, W, 60, 0, '#92400e'); rr(0, 1310, W, 18, 0, '#b45309'); for (let x = 60; x < W; x += 260) rr(x, 1380, 22, 110, 4, '#57534e');
  X.fillStyle = '#9ca3af'; X.fillRect(0, 1490, W, 430); X.fillStyle = 'rgba(0,0,0,.08)'; for (let x = 0; x < W; x += 90) for (let y = 1490; y < H; y += 90) X.fillRect(x, y, 86, 86);
  X.font = '64px "Noto Color Emoji"'; X.textAlign = 'center'; X.fillText('⚽', 880, 1450); X.fillText('👟', 200, 1455); X.fillText('🧴', 430, 1290); }
function voile(){ const g = X.createLinearGradient(0, 0, 0, 900); g.addColorStop(0, 'rgba(5,8,20,.75)'); g.addColorStop(1, 'rgba(5,8,20,0)'); X.fillStyle = g; X.fillRect(0, 0, W, 900); }
function cityCam(c){ CAM = Object.assign({x: 0, y: 3.0, z: 2.6, pit: .11, f: 1150, cy: 1150}, c); }
function potes(t, mood){ return Array.from({length: 7}, (_, i) => { const r = rnd(500 + i*7); return {id: 40 + i, x: -6 + i*2 + (r() - .5), z: 13 + r()*6, mode: 'idle', phase: t*2 + i, look: 0, mood: mood || ['laugh', 'talk', 'smile'][i % 3], wave: (i % 3 === 0) && Math.sin(t*3 + i) > 0}; }); }
const NICK = [[1.79, "L'EXTRATERRESTRE 👽", '#0ea5e9', '#082f49'], [3.25, 'EL ORGANISATOR', '#f97316', '#431407'], [4.1, 'LA MACHINA 🤖', '#a855f7', '#2e1065'], [5.21, 'SIR KEVIN 👑', '#eab308', '#422006']];
const SCENES = {
  // accroche : city vide, le ballon roule tout seul, les potes sur leur téléphone
  seul: (u, t) => { cityCam({z: 2.6 + u*.12}); DARK = .2; drawScene(t, []); DARK = 0; voile();
    [['ilyes', -1.45, 7.6, 'triste', 1], ['sofiane', 1.55, 7.8, 'neutre', -1], ['yanis', -.7, 13, 'triste', 1], ['karim', 1.2, 13.4, 'triste', -1]].sort((a, b) => b[2] - a[2]).forEach(([n, x, z, m, l]) => toonW(x, z, Object.assign({}, who(n), {mood: m, look: l, arms: {l: 'down', r: 'phone'}}), t));
    const bx = -.95 + u*.5, p = P(bx, .13, 7.1 + u*.12); if (p) soccer(p[0], p[1], .17*p[2], bx*6); },
  hook: (u, t) => { cityCam({x: Math.sin(t*.3)*.3}); drawScene(t, potes(t, 'laugh')); X.fillStyle = 'rgba(253,224,71,.12)'; X.fillRect(0, 0, W, H); voile(); toon(540, 1760 - 8.75*90, 90, K({mood: 'serieux', look: 0, arms: {l: 'hip', r: 'hip'}}), t); },
  surnoms: (u, t) => { const tt = 1.79 + u; let n = 0; NICK.forEach((q, i) => { if (tt >= q[0]) n = i; }); const [t0, s, c1, c2] = NICK[n], k = ease(cl((tt - t0)/.18, 0, 1));
    cityCam([{x: -2.5, z: 3.2}, {x: 2.5, z: 2.4, y: 2.4}, {x: 0, z: 1.6, y: 3.6, pit: .16}, {x: 0, z: 3.0}][n]); drawScene(t, potes(t, n === 3 ? 'smile' : 'laugh')); X.fillStyle = c1 + '33'; X.fillRect(0, 0, W, H); voile(); if (tt - t0 < .08){ X.fillStyle = 'rgba(255,255,255,.6)'; X.fillRect(0, 0, W, H); } toon(540 + (n % 2 ? 40 : -40), 1780 - 8.75*92, 92, K({mood: ['surpris', 'rire', 'serieux', 'content'][n], look: n % 2 ? -1 : 1, arms: [{l: 'up', r: 'up'}, {l: 'point', r: 'hip'}, {l: 'hip', r: 'hip'}, {l: 'shrug', r: 'shrug'}][n]}), t);
    pillM(s, 540, 640, 84 + 20*(1 - k), '#ffffff', c2, k, n % 2 ? .04 : -.04); },
  dimanche: (u, t) => { CAM = {x: 0, y: 3.2, z: 2.5, pit: .12, f: 1150, cy: 1150}; DARK = .15; drawScene(t, [{id: 80, x: -1.5, z: 9, mode: 'idle', phase: t, look: 1, mood: 'content'}]); DARK = 0;
    pillM('DIMANCHE 07:00 ☀️', 540, 640, 64, '#0c0f14', '#fde047', ease(cl(u/.2, 0, 1))); pillM('LES AUTRES : 😴', 540, 780, 50, '#ffffff', '#111827', ease(cl((u - .9)/.2, 0, 1)), .03); },
  trone: (u, t) => { cityCam({z: 3.4, y: 2.2, pit: .06}); DARK = .55; drawScene(t, potes(t, 'smile')); DARK = 0; X.save(); X.globalCompositeOperation = 'lighter'; const sp = X.createRadialGradient(540, 1250, 40, 540, 1250, 620); sp.addColorStop(0, 'rgba(253,224,71,.35)'); sp.addColorStop(1, 'rgba(253,224,71,0)'); X.fillStyle = sp; X.fillRect(0, 0, W, H); X.restore(); trone(540, 1700); toon(540, 1660 - 8.75*80, 80, K({mood: 'serieux', look: 0, arms: {l: 'hip', r: 'hip'}}), t); },
  appli: (u, t) => { vestiaire(t); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#1d4ed8'); phoneKey(); },
  gateau: (u, t) => { vestiaire(t); toon(540, 1350 - 8.75*70, 70, K({mood: 'rire', look: 0, arms: {l: 'up', r: 'up'}}), t); gateau(540, 1650, t);
    for (let i = 0; i < 40; i++){ const r = rnd(300 + i), x = r()*W, y = ((r()*H) + t*(120 + r()*80)) % H; X.save(); X.translate(x, y); X.rotate(t*3 + i); X.fillStyle = ['#fde047', '#fff', '#60a5fa', '#4ade80'][i % 4]; X.fillRect(-8, -4, 16, 8); X.restore(); } },
  musee: (u, t) => { const g = X.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#3f2d20'); g.addColorStop(1, '#1c130c'); X.fillStyle = g; X.fillRect(0, 0, W, H);
    X.fillStyle = 'rgba(253,224,71,.08)'; for (let i = 0; i < 3; i++){ X.beginPath(); X.moveTo(200 + i*340, 380); X.lineTo(80 + i*340, 1200); X.lineTo(320 + i*340, 1200); X.closePath(); X.fill(); }
    [['NEWTON', '🍎', 0], ['DE VINCI', '🎨', .45], ['CÉSAR', '🏛️', .9]].forEach(([n, e, d], i) => portrait(190 + i*350, 760, n, e, t, ease(cl((u - d)/.25, 0, 1))));
    X.fillStyle = '#5c4033'; X.fillRect(0, 1420, W, 500); },
  honneur: (u, t) => { cityCam({z: 3.0, x: Math.sin(t*.4)*.4}); DARK = .45; drawScene(t, potes(t, 'laugh').map((a, i) => Object.assign(a, {wave: Math.sin(t*5 + i) > 0}))); DARK = 0; for (let i = 0; i < 2; i++){ X.save(); X.globalCompositeOperation = 'lighter'; X.fillStyle = 'rgba(255,255,220,.13)'; X.beginPath(); const sx = i ? 1000 : 80; X.moveTo(sx, 0); X.lineTo(440 + Math.sin(t + i)*60, 1800); X.lineTo(700 + Math.sin(t + i)*60, 1800); X.closePath(); X.fill(); X.restore(); } toon(540, 1760 - 8.75*88, 88, K({mood: u > 2.6 ? 'rire' : 'serieux', look: 0, arms: {l: 'up', r: 'hip'}}), t);
    const M = [['🥇', 0, 'SATISFACTION'], ['🏅', .94, 'FIERTÉ'], ['🏆', 1.76, 'HONNEUR']]; M.forEach(([e, d, s], i) => { const k = ease(cl((u - d)/.2, 0, 1)); if (k <= 0) return; X.save(); X.globalAlpha = k; X.translate(230 + i*310, 560); X.scale(.6 + .4*k, .6 + .4*k);
      X.font = '120px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(e, 0, 0); X.restore(); });
    if (u > 6.4) pillM('TAGUE TON ORGANISATEUR 👇', 540, 780, 58, '#0c0f14', '#fde047', ease(cl((u - 6.4)/.2, 0, 1))); },
  lien: (u, t) => { cityCam({z: 3.0 + u*.2}); drawScene(t, potes(t)); X.fillStyle = 'rgba(5,10,25,.62)'; X.fillRect(0, 0, W, H); const k = ease(cl(u/.3, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 90, 520, 180, 192); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 740, lw, lh); X.restore();
    chrono(540, 1045, 110, cl(u/3.2, 0, 1), u, k); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : plaque de trophée « ORGANISATEUR DE L'ANNÉE »
const DATA_END = { card: (t) => { cityCam({z: 2.6 + t*.25, y: 2.4, pit: .07}); DARK = .3; drawScene(t, potes(t, 'laugh').map((a, i) => Object.assign(a, {wave: Math.sin(t*5 + i) > 0}))); DARK = 0; X.fillStyle = `rgba(5,10,25,${.5*ease(cl(t/.4, 0, 1))})`; X.fillRect(0, 0, W, H);
  const k = ease(cl(t/.4, 0, 1)); X.save(); X.globalAlpha = k; X.font = '260px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🏆', 540, 420); X.restore();
  X.save(); X.globalAlpha = ease(cl((t - .3)/.3, 0, 1)); rr(150, 590, 780, 230, 20, '#0c0f14'); X.strokeStyle = '#facc15'; X.lineWidth = 8; X.strokeRect(170, 610, 740, 190);
  X.fillStyle = '#facc15'; X.font = '400 50px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('ORGANISATEUR DE L\'ANNÉE', 540, 660); X.fillStyle = '#fff'; X.font = '400 90px Anton'; X.fillText('TON POTE', 540, 750); X.restore();
  aText('TAGUE TON ORGANISATEUR 👇', 540, 925, 62, '#ffffff', cl((t - .7)/.3, 0, 1));
  const q = ease(cl((t - 1)/.45, 0, 1)); X.save(); X.globalAlpha = q; X.drawImage(IMGS.pin, 540 - 60*q, 1170 - 130*q, 120*q, 130*q); X.restore();
  X.save(); X.globalAlpha = cl((t - 1.1)/.35, 0, 1); const lw = 560, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1185, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1360, '#16a34a', '#fff', cl((t - 1.3)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1460, '#0c0f14', '#fde047', cl((t - 1.4)/.3, 0, 1));
  badgeAt('🏆 CRÉE TON MATCH ? APPUIE ICI', 1700, cl((t - 1.6)/.3, 0, 1)); } };
