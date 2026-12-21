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
// décor de fête : salle à manger, sapin, guirlande, table dressée (utilisé seulement le 24 et le 25)
function salleNoel(t){ const g = X.createLinearGradient(0, 0, 0, 1400); g.addColorStop(0, '#3b1d2e'); g.addColorStop(1, '#5b2b33'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  // fenêtre de nuit avec neige
  rr(640, 500, 340, 360, 12, '#0f172a'); X.fillStyle = '#e2e8f0'; for (let i = 0; i < 26; i++){ const x = 650 + (i*53) % 320, y = 510 + (i*97 + t*60) % 340; X.beginPath(); X.arc(x, y, 3 + i % 3, 0, 7); X.fill(); }
  X.strokeStyle = '#e5e7eb'; X.lineWidth = 12; X.strokeRect(640, 500, 340, 360);
  // sapin
  X.fillStyle = '#166534'; for (let i = 0; i < 4; i++){ const w = 140 + i*60, y = 560 + i*110; X.beginPath(); X.moveTo(200, y - 90); X.lineTo(200 - w/2, y + 60); X.lineTo(200 + w/2, y + 60); X.closePath(); X.fill(); }
  rr(180, 1000, 40, 60, 4, '#78350f'); X.font = '60px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('⭐', 200, 470);
  for (let i = 0; i < 12; i++){ X.fillStyle = ['#ef4444', '#facc15', '#60a5fa', '#f472b6'][i % 4]; X.globalAlpha = .6 + .4*Math.sin(t*5 + i); X.beginPath(); X.arc(130 + (i*47) % 150, 600 + Math.floor(i/3)*110, 9, 0, 7); X.fill(); } X.globalAlpha = 1;
  // guirlande au plafond
  for (let i = 0; i < 14; i++){ const x = 40 + i*75, y = 200 + 22*Math.sin(i*.9); X.fillStyle = ['#f87171', '#facc15', '#4ade80', '#60a5fa'][i % 4]; X.globalAlpha = .55 + .45*Math.sin(t*5 + i); X.beginPath(); X.arc(x, y, 10, 0, 7); X.fill(); } X.globalAlpha = 1;
  X.fillStyle = '#2a1a14'; X.fillRect(0, 1380, W, 540); }
function table(y, plats){ // nappe + plats posés
  rr(40, y, 1000, 60, 14, '#f8fafc'); rr(40, y + 50, 1000, 330, 0, '#dc2626'); X.fillStyle = 'rgba(255,255,255,.15)'; for (let x = 60; x < 1040; x += 80) X.fillRect(x, y + 50, 30, 330);
  X.font = '84px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'alphabetic'; plats.forEach(([e, x]) => X.fillText(e, x, y + 30));
  X.fillStyle = '#fde68a'; [[220, 'c'], [860, 'c']].forEach(([x]) => { rr(x - 8, y - 90, 16, 90, 4, '#fef3c7'); X.globalAlpha = .8; X.beginPath(); X.ellipse(x, y - 102, 10, 18, 0, 0, 7); X.fill(); X.globalAlpha = 1; }); }
function bulle(x, y, s, a, col = '#ffffff'){ if (a <= 0) return; X.save(); X.globalAlpha = a; X.font = '800 40px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 60; rr(x - w/2, y - 50, w, 100, 30, col); X.fillStyle = col; X.beginPath(); X.moveTo(x - 20, y + 48); X.lineTo(x + 20, y + 48); X.lineTo(x, y + 80); X.fill();
  X.fillStyle = '#111'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, x, y + 2); X.restore(); }
function compteur(x, y, s, a, c = '#ef4444'){ if (a <= 0) return; X.save(); X.globalAlpha = a; X.translate(x, y); X.rotate(.12); X.scale(.7 + .3*a, .7 + .3*a); rr(-110, -48, 220, 96, 20, c); X.fillStyle = '#fff'; X.font = '400 62px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 0, 4); X.restore(); }
function lienScene(u, t, dur){ salleNoel(t); X.fillStyle = 'rgba(5,8,20,.55)'; X.fillRect(0, 0, W, H);
  const k = ease(cl(u/.3, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 90, 520, 180, 192); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 740, lw, lh); X.restore();
  chrono(540, 1045, 110, cl(u/dur, 0, 1), u, k); }
const ME = who('presentateur', {});
const TONTON = who('sofiane', {beard: 'barbe', topType: 'sweat', top: '#7c2d12', pants: '#1f2937'});
const MAMIE = who('lina', {hc: '#d1d5db', top: '#7c3aed', topType: 'sweat', pants: '#334155'});
// « La bûche elle part » — 25/12 (sans wallah ni zarma)
function buche(x, y, s, a = 1){ X.save(); X.globalAlpha = a; X.translate(x, y); X.scale(s, s); rr(-120, -50, 240, 100, 50, '#78350f'); X.strokeStyle = '#a16207'; X.lineWidth = 6; for (let i = -80; i <= 80; i += 40){ X.beginPath(); X.moveTo(i - 20, -40); X.quadraticCurveTo(i, 0, i - 20, 40); X.stroke(); }
  el(120, 0, 34, 48, '#a16207'); X.strokeStyle = '#78350f'; X.lineWidth = 4; X.beginPath(); X.arc(120, 0, 18, 0, 6); X.stroke(); X.fillStyle = '#f8fafc'; X.beginPath(); X.ellipse(-30, -50, 70, 14, 0, 0, 7); X.fill(); X.restore(); }
const SCENES = {
  hook: (u, t) => { salleNoel(t); toon(540, 1500 - 8.75*84, 84, Object.assign({}, ME, {mood: u > 1.4 ? 'surpris' : 'rire', look: 0, arms: {l: 'hip', r: 'hip'}}), t); table(1140, [['🍽️', 300], ['🦴', 540], ['🍽️', 780]]);
    for (let i = 0; i < 3; i++){ const k = ease(cl((u - .9 - i*.18)/.2, 0, 1)); compteur(220 + i*320, 960, 'BÛCHE ' + (i + 1) + ' ✅', k, '#7c2d12'); } },
  buffet: (u, t) => { salleNoel(t); toon(540, 1720 - 8.75*90, 90, Object.assign({}, ME, {mood: 'triste', look: 0, arms: {l: 'shrug', r: 'shrug'}}), t);
    const k = ease(cl((u - 1.3)/.25, 0, 1)); X.save(); X.globalAlpha = k; X.translate(540, 700); X.rotate(-.05); X.scale(.6 + .4*k, .6 + .4*k); rr(-250, -60, 500, 120, 16, '#facc15'); X.fillStyle = '#111'; X.font = '400 64px Anton, "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🍽️ BUFFET À VOLONTÉ', 0, 4); X.restore(); },
  appli: (u, t) => { salleNoel(t); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#166534'); phoneKey(); },
  course: (u, t) => { CAM = {x: Math.sin(u*.4)*.5, y: 2.6, z: 3.2, pit: .09, f: 1200, cy: 1120};
    const J = Array.from({length: 8}, (_, i) => { const r = rnd(700 + i*3); return {id: 40 + i, x: cl(-6 + r()*12 + Math.sin(t*.9 + i)*1.8, -7.5, 7.5), z: 12 + r()*10, mode: 'walk', phase: t*2 + i, look: Math.sign(Math.cos(t*.9 + i)) || 1, mood: ['laugh', 'talk', 'surprised'][i % 3]}; });
    drawScene(t, J); const w = walkTo([-2.2, 9.5], [1.6, 9.5], 0, 3.2, u); toonW(w.x, w.z, Object.assign({}, ME, {mood: 'rire', walk: w.walking, look: 1}), t);
    const n = Math.min(3, Math.floor(u/0.9)); for (let i = 0; i < 3; i++){ const gone = i < n, k = gone ? cl((u - (i + 1)*.9)/.5, 0, 1) : 0; buche(220 + i*320, 700 - k*500, .7*(1 - .6*k), 1 - k); if (gone) compteur(220 + i*320, 840, '-1 🔥', 1 - k*.6, '#16a34a'); } },
  lien: (u, t) => lienScene(u, t, 2.7),
};
SCENES.appli.appli = true;
// affiche de fin inédite : 3 bûches barrées → calendrier « chaque semaine »
const DATA_END = { card: (t) => { salleNoel(t + 40); X.fillStyle = `rgba(10,6,20,${.62*ease(cl(t/.4, 0, 1))})`; X.fillRect(0, 0, W, H);
  for (let i = 0; i < 3; i++){ const k = ease(cl((t - .1 - i*.12)/.3, 0, 1)); buche(220 + i*320, 330, .75, k); if (t > .6 + i*.15){ X.strokeStyle = '#ef4444'; X.lineWidth = 14; X.lineCap = 'round'; X.beginPath(); X.moveTo(120 + i*320, 280); X.lineTo(320 + i*320, 380); X.stroke(); } }
  const days = ['LUN', 'MAR', 'MER', 'JEU', 'VEN', 'SAM', 'DIM']; for (let i = 0; i < 4; i++){ const k = ease(cl((t - .9 - i*.1)/.25, 0, 1)); X.save(); X.globalAlpha = k; rr(130 + i*210, 480, 190, 150, 20, '#f8fafc'); rr(130 + i*210, 480, 190, 46, 20, '#16a34a');
    X.fillStyle = '#fff'; X.font = '800 28px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('SEM. ' + (i + 1), 225 + i*210, 504); X.font = '60px "Noto Color Emoji"'; X.fillText('⚽', 225 + i*210, 580); X.restore(); }
  aText('UN MATCH CHAQUE SEMAINE', 540, 740, 72, '#facc15', cl((t - 1.1)/.3, 0, 1));
  aText('TAGUE LE POTE QUI A', 540, 880, 72, '#ffffff', cl((t - 1.2)/.3, 0, 1)); aText('FINI LA BÛCHE 🍰👇', 540, 965, 72, '#ffffff', cl((t - 1.3)/.3, 0, 1));
  const q = ease(cl((t - 1.4)/.45, 0, 1)); X.save(); X.globalAlpha = q; X.drawImage(IMGS.pin, 540 - 60*q, 1190 - 130*q, 120*q, 130*q); X.restore();
  X.save(); X.globalAlpha = cl((t - 1.5)/.35, 0, 1); const lw = 560, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1205, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1380, '#16a34a', '#fff', cl((t - 1.6)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1480, '#facc15', '#111', cl((t - 1.7)/.3, 0, 1));
  badgeAt('🎄 JOYEUX NOËL · APPUIE ICI', 1700, cl((t - 1.9)/.3, 0, 1)); } };
