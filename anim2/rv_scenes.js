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
// « Réveillon : t'échapper de la table » — 24/12 (sans wallah ni zarma)
const SCENES = {
  hook: (u, t) => { salleNoel(t); toon(760, 1500 - 8.75*80, 80, Object.assign({}, TONTON, {mood: 'rire', look: -1, arms: {l: 'point', r: 'hip'}}), t); toon(320, 1500 - 8.75*80, 80, Object.assign({}, ME, {mood: u > 2.4 ? 'colere' : 'neutre', look: 1}), t);
    table(1140, [['🍗', 540], ['🥖', 380], ['🥗', 700]]); bulle(760, 560, 'Et la copine alors ? 😏', ease(cl((u - 1)/.2, 0, 1))); compteur(900, 820, 'x10', ease(cl((u - 2.2)/.2, 0, 1))); },
  mamie: (u, t) => { salleNoel(t); toon(320, 1500 - 8.75*80, 80, Object.assign({}, ME, {mood: 'triste', look: 1, arms: {l: 'down', r: 'shrug'}}), t); toon(760, 1500 - 8.75*80, 80, Object.assign({}, MAMIE, {mood: 'content', look: -1, arms: {l: 'up', r: 'down'}}), t);
    table(1140, [['🥘', 540], ['🥘', 400], ['🥘', 680]]); bulle(760, 560, 'Encore un peu de gratin ? 🥘', ease(cl(u/.2, 0, 1))); compteur(330, 760, 'NON x3', ease(cl((u - 2)/.2, 0, 1))); },
  envie: (u, t) => { salleNoel(t); const k = ease(cl((u - 1.3)/.25, 0, 1)); X.save(); X.globalAlpha = .4 + .6*k; rr(700, 900, 260, 480, 10, '#78350f'); X.fillStyle = '#facc15'; X.beginPath(); X.arc(920, 1150, 12, 0, 7); X.fill();
      X.shadowColor = '#22c55e'; X.shadowBlur = 40*k; rr(700, 820, 260, 70, 12, '#16a34a'); X.fillStyle = '#fff'; X.font = '400 50px Anton, "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🚪 SORTIE', 830, 857); X.restore();
    toon(380, 1700 - 8.75*84, 84, Object.assign({}, ME, {mood: u > 1.3 ? 'rire' : 'surpris', look: 1, arms: {l: 'down', r: 'point'}}), t); },
  appli: (u, t) => { salleNoel(t); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#166534'); phoneKey(); },
  excuse: (u, t) => { salleNoel(t); toon(760, 1500 - 8.75*80, 80, Object.assign({}, TONTON, {mood: 'surpris', look: -1}), t); table(1140, [['🍗', 540], ['🥘', 380], ['🎁', 700]]);
    const w = walkTo([-.5, 9], [-3.8, 9], .2, 1.6, u); const x = 540 + w.x*90; toon(x, 1700 - 8.75*84, 84, Object.assign({}, ME, {mood: 'rire', walk: w.walking, look: -1, arms: {l: 'up', r: 'down'}}), t);
    bulle(x, 700, 'J\'ai match demain 👋⚽', ease(cl((u - .9)/.2, 0, 1)), '#bbf7d0'); },
  lien: (u, t) => lienScene(u, t, 2.85),
};
SCENES.appli.appli = true;
// affiche de fin inédite : l'assiette du réveillon… avec le pin FootZone dedans
const DATA_END = { card: (t) => { salleNoel(t + 40); X.fillStyle = `rgba(10,6,20,${.62*ease(cl(t/.4, 0, 1))})`; X.fillRect(0, 0, W, H);
  const k = ease(cl((t - .2)/.4, 0, 1)); X.save(); X.globalAlpha = k; X.fillStyle = '#f8fafc'; X.beginPath(); X.arc(540, 520, 230*k, 0, 7); X.fill(); X.strokeStyle = '#cbd5e1'; X.lineWidth = 10; X.beginPath(); X.arc(540, 520, 180*k, 0, 7); X.stroke();
  X.drawImage(IMGS.pin, 540 - 80*k, 520 - 86*k, 160*k, 172*k); X.font = '80px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🍴', 260, 520); X.fillText('🔪', 820, 520); X.restore();
  aText('LE PLAT DU SOIR :', 540, 830, 70, '#ffffff', cl((t - .6)/.3, 0, 1)); aText('UN MATCH DEMAIN ⚽', 540, 920, 84, '#facc15', cl((t - .7)/.3, 0, 1));
  aText('TAGUE LE POTE QUI VA', 540, 1050, 58, '#ffffff', cl((t - .9)/.3, 0, 1)); aText('SE FAIRE CUISINER CE SOIR 😭👇', 540, 1120, 58, '#ffffff', cl((t - 1)/.3, 0, 1));
  X.save(); X.globalAlpha = cl((t - 1.2)/.35, 0, 1); const lw = 560, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1200, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1380, '#16a34a', '#fff', cl((t - 1.4)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1480, '#facc15', '#111', cl((t - 1.5)/.3, 0, 1));
  badgeAt('✨ BON RÉVEILLON · APPUIE ICI', 1700, cl((t - 1.7)/.3, 0, 1)); } };
