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
// « Avis de recherche : Karim » — « j'arrive dans 2 min » il y a 40 min ; FootZone : terrain en message + itinéraire
const KAR = who('karim', {topType: 'sweat', top: '#b91c1c', pants: '#334155'});
function rue(t){ // mur de briques, arrêt de bus, trottoir, ciel du soir
  const g = X.createLinearGradient(0, 0, 0, 900); g.addColorStop(0, '#1e1b4b'); g.addColorStop(1, '#f97316'); X.fillStyle = g; X.fillRect(0, 0, W, 900);
  X.fillStyle = '#fde68a'; X.beginPath(); X.arc(880, 300, 60, 0, 7); X.fill();
  X.fillStyle = '#7f1d1d'; X.fillRect(0, 420, W, 1000); X.strokeStyle = 'rgba(0,0,0,.25)'; X.lineWidth = 3;
  for (let r = 0, y = 420; y < 1420; y += 50, r++){ X.beginPath(); X.moveTo(0, y); X.lineTo(W, y); X.stroke(); for (let x = (r % 2)*60; x < W; x += 120){ X.beginPath(); X.moveTo(x, y); X.lineTo(x, y + 50); X.stroke(); } }
  // graffiti
  X.save(); X.globalAlpha = .55; X.fillStyle = '#22d3ee'; X.font = '400 120px Anton'; X.rotate(-.06); X.fillText('CITY 69', 40, 1330); X.restore();
  // arrêt de bus
  rr(800, 760, 20, 680, 6, '#64748b'); rr(700, 700, 300, 90, 16, '#0f172a'); X.fillStyle = '#facc15'; X.font = '800 30px Inter, "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🚌 BUS 42 · 18:40', 850, 745);
  X.fillStyle = '#57534e'; X.fillRect(0, 1420, W, 500); X.fillStyle = '#a8a29e'; X.fillRect(0, 1420, W, 26); }
function affiche(u, t){ // affiche « AVIS DE RECHERCHE » collée au mur
  X.save(); X.translate(430, 860); X.rotate(-.03); const w = 640, h = 760;
  rr(-w/2 + 10, -h/2 + 14, w, h, 6, 'rgba(0,0,0,.35)'); rr(-w/2, -h/2, w, h, 6, '#fef3c7'); X.strokeStyle = '#92400e'; X.lineWidth = 6; X.strokeRect(-w/2 + 20, -h/2 + 20, w - 40, h - 40);
  X.fillStyle = '#7c2d12'; X.font = '400 82px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('AVIS DE RECHERCHE', 0, -h/2 + 85);
  rr(-150, -h/2 + 140, 300, 280, 10, '#e7e5e4'); X.save(); X.beginPath(); X.rect(-150, -h/2 + 140, 300, 280); X.clip(); toon(0, -h/2 + 140 + 50, 46, Object.assign({}, KAR, {mood: 'content', look: 0}), t); X.restore();
  X.fillStyle = '#111'; X.font = '400 90px Anton'; X.fillText('KARIM', 0, 95);
  X.font = '700 30px Inter'; X.fillStyle = '#44403c'; X.fillText('Dernier message :', 0, 150);
  X.font = '800 40px Inter, "Noto Color Emoji"'; X.fillStyle = '#111'; X.fillText('« J\'arrive dans 2 min 🏃 »', 0, 195);
  if (u > 4.4){ const k = ease(cl((u - 4.4)/.25, 0, 1)); X.save(); X.globalAlpha = k; X.rotate(-.12); X.scale(.6 + .4*k, .6 + .4*k); X.strokeStyle = '#dc2626'; X.lineWidth = 8; X.strokeRect(-230, 240, 460, 90); X.fillStyle = '#dc2626'; X.font = '400 58px Anton'; X.fillText('IL Y A 40 MIN', 0, 288); X.restore(); }
  X.restore(); }
function chambre(t, u){ const g = X.createLinearGradient(0, 0, 0, 1400); g.addColorStop(0, '#1e3a5f'); g.addColorStop(1, '#334155'); X.fillStyle = g; X.fillRect(0, 0, W, 1400);
  // poster + horloge murale 18:40
  rr(90, 560, 260, 360, 8, '#0f172a'); X.fillStyle = '#22c55e'; X.font = '120px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('⚽', 220, 740);
  X.fillStyle = '#f8fafc'; X.beginPath(); X.arc(860, 640, 95, 0, 7); X.fill(); X.strokeStyle = '#0f172a'; X.lineWidth = 8; X.stroke(); X.fillStyle = '#0f172a'; X.font = '400 56px Anton'; X.fillText('18:40', 860, 645);
  // commode ouverte, chaussettes partout
  rr(620, 1000, 360, 330, 14, '#92400e'); rr(600, 1080, 400, 90, 10, '#b45309'); for (let i = 0; i < 6; i++){ X.font = '64px "Noto Color Emoji"'; X.fillText('🧦', 640 + i*62, 1060 - 20*Math.abs(Math.sin(t*3 + i))); }
  X.fillStyle = '#44403c'; X.fillRect(0, 1400, W, 520); }
const SCENES = {
  // accroche : l'affiche dans la rue
  hook: (u, t) => { rue(t); affiche(u, t); },
  // la vraie appli : terrain envoyé en message → Y aller → itinéraire
  appli: (u, t) => { rue(t); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#166534'); phoneKey(); },
  // pendant ce temps, Karim choisit ses chaussettes
  excuse: (u, t) => { chambre(t, u); const alt = Math.floor(u*2.2) % 2;
    toon(400, 1910 - 8.75*70, 70, Object.assign({}, KAR, {topType: 'tee', mood: u > 2.6 ? 'surpris' : 'neutre', look: alt ? 1 : -1, arms: {l: 'shrug', r: 'shrug'}}), t);
    [['🧦', 170, '#ef4444', 'ROUGE ?'], ['🧦', 640, '#3b82f6', 'BLEUE ?']].forEach(([e, x, c, s], i) => { const on = i === alt; X.save(); X.globalAlpha = on ? 1 : .45; X.translate(x, 1000); X.scale(on ? 1.15 : .9, on ? 1.15 : .9);
      rr(-120, -70, 240, 140, 30, c); X.fillStyle = '#fff'; X.font = '400 52px Anton, "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(e + ' ' + s, 0, 4); X.restore(); }); },
  // pas besoin de télécharger : le lien + chrono
  lien: (u, t) => { rue(t); X.fillStyle = 'rgba(5,8,20,.55)'; X.fillRect(0, 0, W, H);
    const k = ease(cl(u/.3, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 90, 520, 180, 192); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 740, lw, lh); X.restore();
    chrono(540, 1045, 110, cl(u/2.85, 0, 1), u, k); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : « RETROUVÉ » tamponné sur l'avis de recherche
const DATA_END = { card: (t) => { rue(t + 40); X.fillStyle = `rgba(10,6,20,${.6*ease(cl(t/.4, 0, 1))})`; X.fillRect(0, 0, W, H);
  X.save(); X.translate(540, 560); X.rotate(.04); rr(-260, -200, 520, 400, 6, '#fef3c7'); X.fillStyle = '#7c2d12'; X.font = '400 60px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('AVIS DE RECHERCHE', 0, -140);
  X.fillStyle = '#111'; X.font = '400 120px Anton'; X.fillText('KARIM', 0, 10); const k = ease(cl((t - .4)/.25, 0, 1));
  if (k > 0){ X.save(); X.globalAlpha = k; X.rotate(-.2); X.scale(2 - k, 2 - k); X.strokeStyle = '#16a34a'; X.lineWidth = 12; X.strokeRect(-230, 60, 460, 110); X.fillStyle = '#16a34a'; X.font = '400 80px Anton'; X.fillText('RETROUVÉ ✅', 0, 118); X.restore(); } X.restore();
  aText('TAGUE TON KARIM 🚨👇', 540, 860, 80, '#facc15', cl((t - .8)/.3, 0, 1));
  const q = ease(cl((t - 1.1)/.45, 0, 1)); X.save(); X.globalAlpha = q; X.drawImage(IMGS.pin, 540 - 65*q, 1110 - 140*q, 130*q, 140*q); X.restore();
  X.save(); X.globalAlpha = cl((t - 1.2)/.35, 0, 1); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1130, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1320, '#16a34a', '#fff', cl((t - 1.4)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1425, '#facc15', '#111', cl((t - 1.5)/.3, 0, 1));
  badgeAt('🚨 LE TERRAIN EN 1 CLIC ? APPUIE ICI', 1700, cl((t - 1.7)/.3, 0, 1)); } };
