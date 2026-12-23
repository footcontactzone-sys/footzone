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
