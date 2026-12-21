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
// « Le canapé a pris ta forme » — vacances, réveil à 15h ; match chaque semaine jusqu'à la rentrée
const ME = who('presentateur', {});
function salon2(t){ const g = X.createLinearGradient(0, 0, 0, 1300); g.addColorStop(0, '#4c3a5e'); g.addColorStop(1, '#6b4f63'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  // fenêtre : immeubles en plein jour (il est 15h)
  rr(620, 520, 380, 380, 12, '#7dd3fc'); X.fillStyle = '#fde68a'; X.beginPath(); X.arc(930, 590, 40, 0, 7); X.fill();
  for (let b = 0; b < 3; b++){ const bx = 640 + b*120, bh = 200 + (b % 2)*90; rr(bx, 900 - bh, 100, bh, 4, '#475569'); for (let r = 0; r < 5; r++) for (let c = 0; c < 3; c++){ X.fillStyle = rnd(b*31 + r*7 + c)() > .6 ? '#fde68a' : '#1e293b'; X.fillRect(bx + 10 + c*30, 900 - bh + 14 + r*36, 20, 22); } }
  X.strokeStyle = '#e5e7eb'; X.lineWidth = 12; X.strokeRect(620, 520, 380, 380);
  // réveil 15:00
  rr(110, 560, 260, 130, 26, '#111827'); X.fillStyle = '#ef4444'; X.font = '400 96px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText((t % 1) < .5 ? '15:00' : '15 00', 240, 628);
  X.fillStyle = '#3f2a1e'; X.fillRect(0, 1380, W, 540); X.fillStyle = 'rgba(255,255,255,.05)'; for (let x = 0; x < W; x += 140) X.fillRect(x, 1380, 6, 540); }
function canape(x, y, creux){ // canapé avec l'empreinte du corps creusée dans l'assise
  rr(x - 420, y - 260, 840, 230, 60, '#1d4ed8'); rr(x - 450, y - 60, 900, 210, 50, '#2563eb'); rr(x - 490, y - 180, 130, 330, 50, '#1d4ed8'); rr(x + 360, y - 180, 130, 330, 50, '#1d4ed8');
  if (creux > 0){ X.save(); X.globalAlpha = creux; X.fillStyle = 'rgba(15,23,42,.45)'; X.beginPath(); X.ellipse(x - 170, y + 10, 70, 60, 0, 0, 7); X.fill(); X.beginPath(); X.roundRect(x - 110, y - 30, 340, 90, 40); X.fill();
    X.beginPath(); X.roundRect(x + 220, y - 10, 140, 40, 18); X.fill(); X.beginPath(); X.roundRect(x + 220, y + 30, 140, 40, 18); X.fill(); X.restore(); }
  // manette sur l'accoudoir
  rr(x + 380, y - 230, 120, 64, 30, '#111827'); X.fillStyle = '#ef4444'; X.beginPath(); X.arc(x + 470, y - 200, 8, 0, 7); X.fill(); X.fillStyle = '#22c55e'; X.beginPath(); X.arc(x + 410, y - 200, 8, 0, 7); X.fill(); }
const SCENES = {
  // accroche : 15h, réveil, Mehdi en jogging à côté du canapé
  hook: (u, t) => { salon2(t); canape(540, 1300, 1); toon(560, 1800 - 8.75*80, 80, Object.assign({}, ME, {topType: 'sweat', mood: u < 2.5 ? 'triste' : 'surpris', look: 0, arms: {l: 'down', r: 'shrug'}}), t); },
  // l'empreinte dans le canapé
  forme: (u, t) => { salon2(t); canape(540, 1000, 1); const k = ease(cl((u - .9)/.25, 0, 1));
    if (k > 0){ X.save(); X.globalAlpha = k; X.setLineDash([16, 12]); X.strokeStyle = '#facc15'; X.lineWidth = 6; X.beginPath(); X.ellipse(540, 1010, 330, 120, 0, 0, 7); X.stroke(); X.setLineDash([]);
      rr(330, 700, 420, 100, 50, '#facc15'); X.fillStyle = '#111'; X.font = '400 60px Anton, "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('📍 TA FORME', 540, 752); X.restore(); }
    toon(170, 1860 - 8.75*62, 62, Object.assign({}, ME, {mood: 'surpris', look: 1, arms: {l: 'point', r: 'down'}}), t); },
  // la vraie appli : nouveau match → répéter
  appli: (u, t) => { salon2(t); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#166534'); phoneKey(); },
  // il sort enfin : il court rejoindre le match au city
  sortie: (u, t) => { CAM = {x: Math.sin(u*.4)*.5, y: 2.6, z: 3.2, pit: .09, f: 1200, cy: 1120};
    const J = Array.from({length: 8}, (_, i) => { const r = rnd(900 + i*3); return {id: 30 + i, x: cl(-6 + r()*12 + Math.sin(t*.9 + i)*1.8, -7.5, 7.5), z: 12 + r()*10, mode: 'walk', phase: t*2 + i, look: Math.sign(Math.cos(t*.9 + i)) || 1, mood: ['laugh', 'talk', 'smile'][i % 3]}; });
    drawScene(t, J); const w = walkTo([-5.5, 7], [-.8, 7.2], .2, 1.8, u); toonW(w.x, w.z, Object.assign({}, ME, {mood: 'rire', walk: w.walking, look: w.walking ? 1 : 0, arms: w.walking ? undefined : {l: 'up', r: 'up'}}), t);
    const p = P(1.5 + Math.sin(t*1.6)*2, .4 + Math.abs(Math.sin(t*3.2))*1.2, 12); if (p) soccer(p[0], p[1], 30, t*8); },
  // pas besoin de télécharger : le lien + chrono
  lien: (u, t) => { salon2(t); X.fillStyle = 'rgba(5,8,20,.55)'; X.fillRect(0, 0, W, H);
    const k = ease(cl(u/.3, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 90, 520, 180, 192); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 740, lw, lh); X.restore();
    chrono(540, 1045, 110, cl(u/2.6, 0, 1), u, k); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : le canapé vide avec l'empreinte et un panneau « PARTI JOUER »
const DATA_END = { card: (t) => { salon2(t + 40); canape(540, 650, 1); X.fillStyle = `rgba(10,6,20,${.55*ease(cl(t/.4, 0, 1))})`; X.fillRect(0, 0, W, H);
  const k0 = ease(cl((t - .3)/.25, 0, 1)); X.save(); X.globalAlpha = k0; X.translate(540, 560); X.rotate(-.06); X.scale(2 - k0, 2 - k0); rr(-230, -60, 460, 120, 14, '#fef3c7'); X.fillStyle = '#16a34a'; X.font = '400 72px Anton, "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('PARTI JOUER ⚽', 0, 4); X.restore();
  aText('TAGUE LE POTE', 540, 920, 88, '#ffffff', cl((t - .7)/.3, 0, 1)); aText('QUI DORT ENCORE 😴👇', 540, 1015, 70, '#facc15', cl((t - .8)/.3, 0, 1));
  const q = ease(cl((t - 1.1)/.45, 0, 1)); X.save(); X.globalAlpha = q; X.drawImage(IMGS.pin, 540 - 60*q, 1190 - 130*q, 120*q, 130*q); X.restore();
  X.save(); X.globalAlpha = cl((t - 1.2)/.35, 0, 1); const lw = 560, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1205, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1380, '#16a34a', '#fff', cl((t - 1.4)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1480, '#facc15', '#111', cl((t - 1.5)/.3, 0, 1));
  badgeAt('🛋️ SORS DU CANAPÉ ? APPUIE ICI', 1700, cl((t - 1.7)/.3, 0, 1)); } };
