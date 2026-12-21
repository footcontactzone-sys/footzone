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
const NICK = [[1.79, "L'EXTRATERRESTRE 👽", '#0ea5e9', '#082f49'], [3.25, 'EL ORGANISATOR', '#f97316', '#431407'], [4.1, 'LA MACHINA 🤖', '#a855f7', '#2e1065'], [5.21, 'SIR KEVIN 👑', '#eab308', '#422006']];
const SCENES = {
  hook: (u, t) => { fondEclat(t, '#facc15', '#78350f'); toon(540, 1760 - 8.75*90, 90, K({mood: 'serieux', look: 0, arms: {l: 'hip', r: 'hip'}}), t); },
  surnoms: (u, t) => { const tt = 1.79 + u; let n = 0; NICK.forEach((q, i) => { if (tt >= q[0]) n = i; }); const [t0, s, c1, c2] = NICK[n], k = ease(cl((tt - t0)/.18, 0, 1));
    fondEclat(t, c1, c2); toon(540 + (n % 2 ? 40 : -40), 1780 - 8.75*92, 92, K({mood: ['surpris', 'rire', 'serieux', 'content'][n], look: n % 2 ? -1 : 1, arms: [{l: 'up', r: 'up'}, {l: 'point', r: 'hip'}, {l: 'hip', r: 'hip'}, {l: 'shrug', r: 'shrug'}][n]}), t);
    pillM(s, 540, 640, 84 + 20*(1 - k), '#ffffff', c2, k, n % 2 ? .04 : -.04); },
  dimanche: (u, t) => { CAM = {x: 0, y: 3.2, z: 2.5, pit: .12, f: 1150, cy: 1150}; DARK = .15; drawScene(t, [{id: 80, x: -1.5, z: 9, mode: 'idle', phase: t, look: 1, mood: 'content'}]); DARK = 0;
    pillM('DIMANCHE 07:00 ☀️', 540, 640, 64, '#0c0f14', '#fde047', ease(cl(u/.2, 0, 1))); pillM('LES AUTRES : 😴', 540, 780, 50, '#ffffff', '#111827', ease(cl((u - .9)/.2, 0, 1)), .03); },
  trone: (u, t) => { fondEclat(t, '#7f1d1d', '#1c0505'); trone(540, 1700); toon(540, 1660 - 8.75*80, 80, K({mood: 'serieux', look: 0, arms: {l: 'hip', r: 'hip'}}), t); },
  appli: (u, t) => { fondEclat(t, '#1d4ed8', '#0b1220'); holdHand(SK.mat, '#1d4ed8'); phoneKey(); },
  gateau: (u, t) => { fondEclat(t, '#f472b6', '#831843'); toon(540, 1350 - 8.75*70, 70, K({mood: 'rire', look: 0, arms: {l: 'up', r: 'up'}}), t); gateau(540, 1650, t);
    for (let i = 0; i < 40; i++){ const r = rnd(300 + i), x = r()*W, y = ((r()*H) + t*(120 + r()*80)) % H; X.save(); X.translate(x, y); X.rotate(t*3 + i); X.fillStyle = ['#fde047', '#fff', '#60a5fa', '#4ade80'][i % 4]; X.fillRect(-8, -4, 16, 8); X.restore(); } },
  musee: (u, t) => { const g = X.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#3f2d20'); g.addColorStop(1, '#1c130c'); X.fillStyle = g; X.fillRect(0, 0, W, H);
    X.fillStyle = 'rgba(253,224,71,.08)'; for (let i = 0; i < 3; i++){ X.beginPath(); X.moveTo(200 + i*340, 380); X.lineTo(80 + i*340, 1200); X.lineTo(320 + i*340, 1200); X.closePath(); X.fill(); }
    [['NEWTON', '🍎', 0], ['DE VINCI', '🎨', .45], ['CÉSAR', '🏛️', .9]].forEach(([n, e, d], i) => portrait(190 + i*350, 760, n, e, t, ease(cl((u - d)/.25, 0, 1))));
    X.fillStyle = '#5c4033'; X.fillRect(0, 1420, W, 500); },
  honneur: (u, t) => { fondEclat(t, '#facc15', '#713f12'); toon(540, 1760 - 8.75*88, 88, K({mood: u > 2.6 ? 'rire' : 'serieux', look: 0, arms: {l: 'up', r: 'hip'}}), t);
    const M = [['🥇', 0, 'SATISFACTION'], ['🏅', .94, 'FIERTÉ'], ['🏆', 1.76, 'HONNEUR']]; M.forEach(([e, d, s], i) => { const k = ease(cl((u - d)/.2, 0, 1)); if (k <= 0) return; X.save(); X.globalAlpha = k; X.translate(230 + i*310, 560); X.scale(.6 + .4*k, .6 + .4*k);
      X.font = '120px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(e, 0, 0); X.restore(); });
    if (u > 6.4) pillM('TAGUE TON ORGANISATEUR 👇', 540, 780, 58, '#0c0f14', '#fde047', ease(cl((u - 6.4)/.2, 0, 1))); },
  lien: (u, t) => { fondEclat(t, '#1f2937', '#0c0f14'); const k = ease(cl(u/.3, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 90, 520, 180, 192); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 740, lw, lh); X.restore();
    chrono(540, 1045, 110, cl(u/3.2, 0, 1), u, k); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : plaque de trophée « ORGANISATEUR DE L'ANNÉE »
const DATA_END = { card: (t) => { fondEclat(t + 40, '#facc15', '#713f12'); X.fillStyle = `rgba(20,10,0,${.35*ease(cl(t/.4, 0, 1))})`; X.fillRect(0, 0, W, H);
  const k = ease(cl(t/.4, 0, 1)); X.save(); X.globalAlpha = k; X.font = '260px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🏆', 540, 420); X.restore();
  X.save(); X.globalAlpha = ease(cl((t - .3)/.3, 0, 1)); rr(150, 590, 780, 230, 20, '#0c0f14'); X.strokeStyle = '#facc15'; X.lineWidth = 8; X.strokeRect(170, 610, 740, 190);
  X.fillStyle = '#facc15'; X.font = '400 50px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('ORGANISATEUR DE L\'ANNÉE', 540, 660); X.fillStyle = '#fff'; X.font = '400 90px Anton'; X.fillText('TON POTE', 540, 750); X.restore();
  aText('TAGUE TON ORGANISATEUR 👇', 540, 925, 62, '#ffffff', cl((t - .7)/.3, 0, 1));
  const q = ease(cl((t - 1)/.45, 0, 1)); X.save(); X.globalAlpha = q; X.drawImage(IMGS.pin, 540 - 60*q, 1170 - 130*q, 120*q, 130*q); X.restore();
  X.save(); X.globalAlpha = cl((t - 1.1)/.35, 0, 1); const lw = 560, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1185, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1360, '#16a34a', '#fff', cl((t - 1.3)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1460, '#0c0f14', '#fde047', cl((t - 1.4)/.3, 0, 1));
  badgeAt('🏆 CRÉE TON MATCH ? APPUIE ICI', 1700, cl((t - 1.6)/.3, 0, 1)); } };
