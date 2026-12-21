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
// « JT du city – édition spéciale : le concours » — annonce du 26/12
const ME = who('presentateur', {});
function maillot(x, y, s, c1, c2, num, rot = 0, a = 1){ X.save(); X.globalAlpha = a; X.translate(x, y); X.rotate(rot); X.scale(s, s);
  X.fillStyle = c1; X.beginPath(); X.moveTo(-60, -95); X.lineTo(-25, -110); X.quadraticCurveTo(0, -92, 25, -110); X.lineTo(60, -95); X.lineTo(105, -55); X.lineTo(80, -20); X.lineTo(62, -32); X.lineTo(62, 110); X.lineTo(-62, 110); X.lineTo(-62, -32); X.lineTo(-80, -20); X.lineTo(-105, -55); X.closePath(); X.fill();
  X.fillStyle = c2; X.fillRect(-62, -10, 124, 22); X.beginPath(); X.moveTo(-25, -110); X.quadraticCurveTo(0, -80, 25, -110); X.quadraticCurveTo(0, -95, -25, -110); X.fill();
  X.fillStyle = '#fff'; X.font = '400 70px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(num, 0, 62); X.restore(); }
function studio(t){ const g = X.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0b1e3a'); g.addColorStop(1, '#112a4f'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  // écrans du plateau
  for (let i = 0; i < 3; i++){ rr(60 + i*330, 520, 300, 190, 14, '#0f172a'); X.fillStyle = ['#16a34a', '#2563eb', '#dc2626'][i]; X.globalAlpha = .35 + .15*Math.sin(t*2 + i); X.fillRect(72 + i*330, 532, 276, 166); X.globalAlpha = 1; }
  X.font = '400 54px Anton'; X.fillStyle = '#fff'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('⚽', 210, 615); X.fillText('👕', 540, 615); X.fillText('🏆', 870, 615);
  X.fillStyle = '#0a1628'; X.fillRect(0, 1420, W, 500); }
function bureau(){ rr(110, 1230, 860, 220, 24, '#1e293b'); rr(110, 1230, 860, 40, 24, '#334155'); X.drawImage(IMGS.pin, 500, 1300, 80, 86); }
function bandeau(t, txt){ rr(0, 1500, W, 90, 0, '#dc2626'); rr(0, 1500, 220, 90, 0, '#7f1d1d'); X.fillStyle = '#fff'; X.font = '400 46px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🔴 DIRECT', 110, 1547);
  X.save(); X.beginPath(); X.rect(220, 1500, W - 220, 90); X.clip(); X.textAlign = 'left'; X.font = '800 38px Inter, "Noto Color Emoji"'; const w = X.measureText(txt).width + 120; const off = (t*220) % w; for (let k = 0; k < 3; k++) X.fillText(txt, 240 - off + k*w, 1548); X.restore(); }
const TICK = 'CONCOURS FOOTZONE · 2 MAILLOTS À GAGNER · DU 26/12 AU 04/01 · ';
const SCENES = {
  jt: (u, t) => { studio(t); toon(540, 1330 - 8.75*78, 78, Object.assign({}, ME, {mood: u > 2 ? 'rire' : 'serieux', look: 0, arms: {l: 'down', r: 'point'}}), t); bureau(); bandeau(t, TICK); },
  maillots: (u, t) => { studio(t); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H);
    const k1 = ease(cl(u/.35, 0, 1)), k2 = ease(cl((u - .2)/.35, 0, 1));
    maillot(330, 960, 1.6*k1, '#1d4ed8', '#facc15', '10', -.12 + Math.sin(t*2)*.04, k1); maillot(750, 960, 1.6*k2, '#16a34a', '#ffffff', '7', .12 - Math.sin(t*2)*.04, k2);
    if (u > .9){ const k = ease(cl((u - .9)/.25, 0, 1)); X.save(); X.globalAlpha = k; rr(240, 640, 600, 96, 48, '#facc15'); X.fillStyle = '#111'; X.font = '400 54px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('LE CLUB DE TON CHOIX', 540, 690); X.restore(); }
    bandeau(t, TICK); },
  appli: (u, t) => { studio(t); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#166534'); phoneKey(); },
  dates: (u, t) => { studio(t); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H);
    [['26', 'DÉC', 300, 0], ['04', 'JANV', 780, .15]].forEach(([d, m, x, dl]) => { const k = ease(cl((u - dl)/.3, 0, 1)); X.save(); X.globalAlpha = k; X.translate(x, 900); X.scale(.6 + .4*k, .6 + .4*k);
      rr(-160, -170, 320, 340, 26, '#f8fafc'); rr(-160, -170, 320, 90, 26, '#dc2626'); X.fillStyle = '#fff'; X.font = '400 56px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(m, 0, -124); X.fillStyle = '#111'; X.font = '400 170px Anton'; X.fillText(d, 0, 50); X.restore(); });
    X.fillStyle = '#facc15'; X.font = '400 120px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('→', 540, 900); bandeau(t, TICK); },
  pote: (u, t) => { CAM = {x: 0, y: 3, z: 2.5, pit: .11, f: 1150, cy: 1150}; drawScene(t, []);
    toon(540, 1760 - 8.75*84, 84, who('yanis', {topType: 'sweat', top: '#ea580c', pants: '#1f2937', mood: u > 2.9 ? 'surpris' : 'rire', look: 0, arms: u > 2.9 ? {l: 'shrug', r: 'shrug'} : {l: 'hip', r: 'up'}}), t);
    const k = ease(cl((u - .3)/.25, 0, 1)); X.save(); X.globalAlpha = k; rr(260, 560, 560, 100, 50, '#ea580c'); X.fillStyle = '#fff'; X.font = '400 56px Anton, "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('« CHAUD DEPUIS 2019 » 🔥', 540, 612); X.restore();
    if (u > 2.9){ const s = ease(cl((u - 2.9)/.2, 0, 1)); X.save(); X.translate(540, 820); X.rotate(-.15); X.scale(2 - s, 2 - s); X.globalAlpha = s; X.strokeStyle = '#facc15'; X.lineWidth = 12; X.strokeRect(-230, -60, 460, 120); X.fillStyle = '#facc15'; X.font = '400 84px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('PROUVE-LE', 0, 6); X.restore(); } },
  lien: (u, t) => { studio(t); X.fillStyle = 'rgba(5,8,20,.55)'; X.fillRect(0, 0, W, H);
    const k = ease(cl(u/.3, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 90, 520, 180, 192); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 740, lw, lh); X.restore();
    chrono(540, 1045, 110, cl(u/2.75, 0, 1), u, k); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : 2 maillots sur cintres + dates + mentions légales du concours
const DATA_END = { card: (t) => { studio(t + 40); X.fillStyle = `rgba(5,10,25,${.6*ease(cl(t/.4, 0, 1))})`; X.fillRect(0, 0, W, H);
  X.strokeStyle = '#94a3b8'; X.lineWidth = 8; X.beginPath(); X.moveTo(140, 300); X.lineTo(940, 300); X.stroke();
  [[330, '#1d4ed8', '#facc15', '1', 0], [750, '#16a34a', '#ffffff', '2', .15]].forEach(([x, c1, c2, n, dl]) => { const k = ease(cl((t - dl)/.35, 0, 1)); const sw = Math.sin(t*2.5 + x)*.05*k;
    X.save(); X.translate(x, 300); X.rotate(sw); X.strokeStyle = '#cbd5e1'; X.lineWidth = 6; X.beginPath(); X.moveTo(0, 0); X.lineTo(0, 40); X.stroke(); X.restore(); maillot(x + sw*200, 470, 1.35*k, c1, c2, n, sw, k); });
  aText('2 MAILLOTS À GAGNER', 540, 740, 86, '#facc15', cl((t - .5)/.3, 0, 1)); aText('DU 26/12 AU 04/01', 540, 840, 70, '#ffffff', cl((t - .6)/.3, 0, 1));
  aText('TAGUE TON POTE « CHAUD » 🔥👇', 540, 950, 58, '#ffffff', cl((t - .8)/.3, 0, 1));
  const q = ease(cl((t - 1)/.45, 0, 1)); X.save(); X.globalAlpha = q; X.drawImage(IMGS.pin, 540 - 55*q, 1160 - 120*q, 110*q, 120*q); X.restore();
  X.save(); X.globalAlpha = cl((t - 1.1)/.35, 0, 1); const lw = 540, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1175, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 42px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 36, w, 72, 36); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1340, '#16a34a', '#fff', cl((t - 1.3)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1435, '#facc15', '#111', cl((t - 1.4)/.3, 0, 1));
  X.save(); X.globalAlpha = cl((t - 1.5)/.3, 0, 1); X.fillStyle = '#cbd5e1'; X.font = '600 26px Inter'; X.textAlign = 'center'; X.fillText('Gratuit, sans achat · règlement dans l\'appli', 540, 1530); X.fillText('Non organisé ni parrainé par Instagram, Facebook ou TikTok', 540, 1570); X.restore();
  badgeAt('👕 PARTICIPER ? APPUIE ICI', 1700, cl((t - 1.7)/.3, 0, 1)); } };
