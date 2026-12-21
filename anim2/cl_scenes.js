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
// « T'es classé combien ? » — le soi-disant meilleur du city est 50e, derrière un gars en Crocs
function snack(t){ const g = X.createLinearGradient(0, 0, 0, 1500); g.addColorStop(0, '#3b2a4a'); g.addColorStop(1, '#5b3b3b'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  // carrelage mural
  X.strokeStyle = 'rgba(255,255,255,.06)'; X.lineWidth = 2; for (let y = 520; y < 1350; y += 60){ X.beginPath(); X.moveTo(0, y); X.lineTo(W, y); X.stroke(); } for (let x = 0; x < W; x += 60){ X.beginPath(); X.moveTo(x, 520); X.lineTo(x, 1350); X.stroke(); }
  // enseigne néon
  rr(150, 560, 780, 140, 24, '#111827'); X.save(); X.shadowColor = '#f97316'; X.shadowBlur = 30 + 8*Math.sin(t*6); X.fillStyle = '#fb923c'; X.font = '400 92px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('SNACK DU CITY', 540, 634); X.restore();
  // menu
  rr(110, 760, 380, 300, 16, '#1f2937'); X.fillStyle = '#facc15'; X.font = '400 44px Anton'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.fillText('MENU', 140, 805);
  X.font = '700 32px Inter, "Noto Color Emoji"'; X.fillStyle = '#e5e7eb'; [['🌯 Tacos', '7 €'], ['🥙 Kebab', '6 €'], ['🍟 Frites', '3 €'], ['🥤 Canette', '1,5 €']].forEach(([a, b], i) => { X.textAlign = 'left'; X.fillText(a, 140, 870 + i*52); X.textAlign = 'right'; X.fillText(b, 460, 870 + i*52); });
  // frigo à canettes
  rr(600, 760, 360, 420, 18, '#0f172a'); rr(620, 780, 320, 380, 10, 'rgba(125,211,252,.18)'); for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++){ rr(640 + c*58, 800 + r*92, 40, 70, 8, ['#ef4444', '#22c55e', '#f59e0b', '#3b82f6', '#a855f7'][(r + c) % 5]); }
  // comptoir + sol
  rr(0, 1250, W, 140, 0, '#78350f'); rr(0, 1240, W, 24, 0, '#a16207'); X.fillStyle = '#292524'; X.fillRect(0, 1390, W, 530); X.fillStyle = 'rgba(255,255,255,.04)'; for (let x = 0; x < W; x += 120) X.fillRect(x, 1390, 4, 530); }
const YA = who('yanis', {topType: 'sweat', top: '#1d4ed8', pants: '#374151'});
function tableau(u){ // classement qui défile jusqu'à la 50e place
  const rows = [[46, 'Nassim', 0], [47, 'Kevin.b', 0], [48, 'Bilal', 0], [49, 'Le gars en Crocs 🩴', 2], [50, 'Yanis « Ballon d\'Or » 😭', 1], [51, 'Moussa', 0]];
  const y0 = 430, h = 650; rr(110, y0, 860, h, 36, 'rgba(15,23,42,.95)'); X.strokeStyle = '#22c55e'; X.lineWidth = 5; X.beginPath(); X.roundRect(110, y0, 860, h, 36); X.stroke();
  X.fillStyle = '#86efac'; X.font = '400 54px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🏆 CLASSEMENT DU CITY', 540, y0 + 60);
  X.save(); X.beginPath(); X.rect(110, y0 + 110, 860, h - 130); X.clip(); const sc = (1 - ease(cl(u/1.9, 0, 1)))*1500;
  rows.forEach(([n, nom, k], i) => { const y = y0 + 130 + i*86 + sc; const crocs = k === 2 && u > 4.6, moi = k === 1 && u > 2.2;
    rr(140, y, 800, 72, 18, moi ? 'rgba(239,68,68,.35)' : crocs ? 'rgba(250,204,21,.3)' : 'rgba(255,255,255,.06)');
    X.fillStyle = moi ? '#fca5a5' : crocs ? '#fde047' : '#94a3b8'; X.font = '400 44px Anton'; X.textAlign = 'left'; X.fillText('#' + n, 165, y + 38);
    X.fillStyle = '#fff'; X.font = '800 34px Inter, "Noto Color Emoji"'; X.fillText(nom, 270, y + 38); X.fillStyle = '#86efac'; X.textAlign = 'right'; X.font = '800 30px Inter'; X.fillText((58 - n) + ' pts', 920, y + 38); });
  X.restore(); }
const SCENES = {
  // accroche : au snack, Yanis se proclame meilleur du city ; Ilyes n'y croit pas
  hook: (u, t) => { snack(t); toon(330, 1760 - 8.75*80, 80, Object.assign({}, YA, {mood: 'rire', look: 1, arms: {l: 'hip', r: 'up'}}), t);
    toon(780, 1760 - 8.75*80, 80, who('ilyes', {topType: 'sweat', top: '#7c2d12', pants: '#1f2937', mood: u > 2.6 ? 'colere' : 'neutre', look: -1, arms: {l: 'hip', r: 'hip'}}), t);
    if (u > 3.3){ const k = ease(cl((u - 3.3)/.2, 0, 1)); X.save(); X.globalAlpha = k; X.translate(780, 900); X.scale(k, k); rr(-150, -60, 300, 120, 30, '#ef4444'); X.fillStyle = '#fff'; X.font = '400 70px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('PREUVE : 0', 0, 4); X.restore(); } },
  // la vraie appli : ClassementZone
  appli: (u, t) => { snack(t); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#1d4ed8'); phoneKey(); },
  // le verdict : 50e, derrière le gars en Crocs
  verdict: (u, t) => { CAM = {x: 0, y: 3.2, z: 2.5, pit: .12, f: 1150, cy: 1150}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H); tableau(u);
    toon(540, 1900 - 8.75*62, 62, Object.assign({}, YA, {mood: u < 2.4 ? 'neutre' : u < 4.6 ? 'surpris' : 'triste', look: 0, arms: u > 2.4 ? {l: 'shrug', r: 'shrug'} : undefined}), t); },
  // pas besoin de télécharger : le lien + chrono
  lien: (u, t) => { snack(t); X.fillStyle = 'rgba(5,8,20,.55)'; X.fillRect(0, 0, W, H);
    const k = ease(cl(u/.3, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 90, 520, 180, 192); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 740, lw, lh); X.restore();
    chrono(540, 1045, 110, cl(u/2.55, 0, 1), u, k); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : podium avec un « ? » sur la 1re marche
const DATA_END = { card: (t) => { snack(t + 40); X.fillStyle = `rgba(10,6,20,${.75*ease(cl(t/.4, 0, 1))})`; X.fillRect(0, 0, W, H);
  const pod = [[2, 330, 210, '#94a3b8'], [1, 540, 300, '#facc15'], [3, 750, 150, '#b45309']];
  pod.forEach(([n, x, h, c], i) => { const k = ease(cl((t - .1 - i*.12)/.35, 0, 1)); const hh = h*k; rr(x - 95, 700 - hh, 190, hh, 12, c); X.save(); X.globalAlpha = k; X.fillStyle = '#111'; X.font = '400 80px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(String(n), x, 700 - hh + 60); X.restore(); });
  X.save(); X.globalAlpha = cl((t - .5)/.3, 0, 1); X.fillStyle = '#facc15'; X.font = '400 130px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('?', 540, 330 + 8*Math.sin(t*5)); X.restore();
  aText('ET TOI, T\'ES CLASSÉ', 540, 790, 84, '#ffffff', cl((t - .7)/.3, 0, 1)); aText('COMBIEN ? 🏆', 540, 885, 84, '#facc15', cl((t - .8)/.3, 0, 1));
  const k = ease(cl((t - 1.1)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 65*k, 1110 - 140*k, 130*k, 140*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1.2)/.35, 0, 1); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1130, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('TAGUE LE « MEILLEUR » DU CITY 👇', 1320, '#16a34a', '#fff', cl((t - 1.4)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1425, '#facc15', '#111', cl((t - 1.5)/.3, 0, 1));
  badgeAt('🏆 TON CLASSEMENT ? APPUIE ICI', 1700, cl((t - 1.7)/.3, 0, 1)); } };
