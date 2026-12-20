// « Il manque 2 gars, 17h59 » — le groupe ne répond pas, Mehdi crée le match sur FootZone, 2 gars du quartier rejoignent
const ATT = [[-5.5, 12], [-2.5, 14.5], [0.2, 15.5], [5, 13], [-4, 18.5], [0, 20], [3.8, 18], [6.2, 21.5], [-6.5, 22], [2, 23.5]].map(([x, z], i) => ({id: 60 + i, x, z, ph: i*1.3}));
const TROUS = [[-2.6, 11], [2.6, 11.4]];   // les 2 places vides
function attente(t, joie){ return ATT.map(a => ({id: a.id, x: a.x + (joie ? Math.sin(t*3 + a.ph)*.25 : 0), z: a.z, mode: joie ? 'walk' : 'idle', phase: t*2 + a.ph,
  look: joie ? (Math.sin(t*2 + a.ph) > 0 ? 1 : -1) : 0, mood: joie ? ['laugh', 'surprised', 'smile'][a.id % 3] : ['angry', 'serious', 'talk'][a.id % 3]})); }
function trou(x, z, a, t){ const p = P(x, 0, z), q = P(x, 1.8, z); if (!p || !q || a <= 0) return; X.save(); X.globalAlpha = a; X.setLineDash([14, 10]); X.lineWidth = 5; X.strokeStyle = '#facc15';
  const h = p[1] - q[1]; X.beginPath(); X.ellipse(p[0], p[1] - h/2, h*.28, h*.55, 0, 0, 7); X.stroke(); X.setLineDash([]);
  X.fillStyle = '#facc15'; X.font = `400 ${h*.5}px Anton`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('?', p[0], p[1] - h/2 + 4*Math.sin(t*5)); X.restore(); }
// panneau horloge 17:59 (le « : » clignote)
function horloge(y, t, txt = '17:59', col = '#ef4444'){ rr(300, y, 480, 190, 30, 'rgba(10,10,14,.92)'); X.strokeStyle = col; X.lineWidth = 6; X.beginPath(); X.roundRect(300, y, 480, 190, 30); X.stroke();
  X.fillStyle = col; X.font = '400 150px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; const s = (t % 1) < .5 ? txt : txt.replace(':', ' '); X.fillText(s, 540, y + 100); }
const ME = who('presentateur', {});
// écran du groupe : message vu par 14, zéro réponse
function ecranGroupe(w, h, u){ X.fillStyle = '#0b141a'; X.fillRect(0, 0, w, h); rr(0, 0, w, 150, 0, '#1f2c34');
  X.fillStyle = '#22c55e'; X.beginPath(); X.arc(70, 90, 40, 0, 7); X.fill(); X.font = '44px "Noto Color Emoji"'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('⚽', 70, 92);
  X.textAlign = 'left'; X.fillStyle = '#fff'; X.font = '800 34px Inter'; X.fillText('Les gars du city 🔥', 130, 75); X.fillStyle = '#94a3b8'; X.font = '600 24px Inter'; X.fillText('Toi, Bilal, Yanis, Rayan +10', 130, 115);
  const b = (y, lines, a, me = true) => { if (a <= 0) return; X.save(); X.globalAlpha = a; X.font = '600 32px Inter, "Noto Color Emoji"'; const bw = Math.max(...lines.map(l => X.measureText(l).width)) + 60, bh = 30 + lines.length*42;
    const x = me ? w - bw - 24 : 24; rr(x, y, bw, bh, 22, me ? '#005c4b' : '#1f2c34'); X.fillStyle = '#e9edef'; X.textAlign = 'left'; X.textBaseline = 'middle'; lines.forEach((l, i) => X.fillText(l, x + 30, y + 36 + i*42));
    X.fillStyle = '#53bdeb'; X.font = '600 22px Inter'; X.textAlign = 'right'; X.fillText('17:5' + (lines.length > 1 ? '6' : '9') + ' ✓✓', x + bw - 18, y + bh - 16); X.restore(); };
  b(220, ['Qui est chaud ce soir 18h ?', 'Il manque 2 gars 🙏'], 1);
  b(355, ['Allô ??? 😭'], ease(cl((u - .9)/.2, 0, 1)));
  b(460, ['Je vois que vous lisez hein 👀'], ease(cl((u - 1.9)/.2, 0, 1)));
  // « Vu par 14 » qui grimpe, réponses : 0
  const n = Math.min(14, Math.floor(u*9)); X.fillStyle = '#94a3b8'; X.font = '700 28px Inter'; X.textAlign = 'center'; X.fillText(`👁 Vu par ${n}`, w/2, 700);
  rr(w/2 - 200, 605, 400, 110, 30, 'rgba(239,68,68,.15)'); X.fillStyle = '#f87171'; X.font = '400 64px Anton'; X.fillText('0 RÉPONSE', w/2, 663);
  if (u > 2.6){ X.font = '64px "Noto Color Emoji"'; X.fillText('🦗', w - 55, 625 - Math.abs(Math.sin(u*7))*40); }
  rr(20, h - 100, w - 40, 76, 38, '#1f2c34'); X.fillStyle = '#64748b'; X.font = '600 28px Inter'; X.textAlign = 'left'; X.fillText('Message', 60, h - 60); }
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
const SCENES = {
  // accroche : 17h59, le match est à 18h, 2 places vides
  hook: (u, t) => { CAM = {x: 0, y: 3.2, z: 2.5, pit: .12, f: 1150, cy: 1150}; DARK = .25; drawScene(t, attente(t, false)); DARK = 0; TROUS.forEach(([x, z]) => trou(x, z, 1, t));
    horloge(600, t); toon(540, 1720 - 8.75*84, 84, Object.assign({}, ME, {mood: u < 1.4 ? 'surpris' : 'colere', look: 0, arms: {l: 'shrug', r: 'shrug'}}), t); },
  // le groupe : vu par 14, zéro réponse
  groupe: (u, t) => { CAM = {x: 0, y: 3.2, z: 2.5, pit: .12, f: 1150, cy: 1150}; DARK = .25; drawScene(t, attente(t, false)); DARK = 0; X.fillStyle = 'rgba(5,8,20,.55)'; X.fillRect(0, 0, W, H);
    phoneFrame(540, 960, 600, 1220, -.02, (w, h) => ecranGroupe(w, h, u)); },
  // la vraie appli : « Créer un match ici » → match créé
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; DARK = .25; drawScene(t, attente(t, false)); DARK = 0; X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#166534'); phoneKey(); },
  // 2 gars du quartier arrivent en courant, le city explose
  arrivee: (u, t) => { CAM = {x: Math.sin(u*.4)*.6, y: 2.6, z: 3.2, pit: .09, f: 1200, cy: 1120}; const ok = u > 2.1;
    const A = [arrival(70, TROUS[0][0], TROUS[0][1], u, 0, 2), arrival(71, TROUS[1][0], TROUS[1][1], u, .25, 2)].map(a => a && Object.assign(a, {mode: a.mode === 'walk' ? 'run' : 'idle', mood: 'laugh', phase: u*3}));
    drawScene(t, attente(t, ok).concat(A)); TROUS.forEach(([x, z], i) => trou(x, z, 1 - cl((u - 1.6 - i*.25)/.3, 0, 1), t));
    horloge(560, t, ok ? '18:00' : '17:59', ok ? '#22c55e' : '#ef4444');
    if (ok){ const k = ease(cl((u - 2.1)/.25, 0, 1)); X.save(); X.globalAlpha = k; X.translate(540, 860); X.scale(.6 + .4*k, .6 + .4*k); rr(-230, -60, 460, 120, 60, '#16a34a'); X.fillStyle = '#fff'; X.font = '400 80px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('12/12 ✅', 0, 4); X.restore(); }
    const p = ok ? P(Math.sin(t*1.7)*3, .4 + Math.abs(Math.sin(t*3.4))*1.4, 15) : null; if (p) soccer(p[0], p[1], 30, t*8); },
  // pas besoin de télécharger : le lien
  lien: (u, t) => { CAM = {x: 0, y: 6.5, z: -1, pit: .22, f: 1150, cy: 1050}; drawScene(t, attente(t, true)); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H);
    const k = ease(cl(u/.3, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 90, 520, 180, 192); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 740, lw, lh); X.restore();
    chrono(540, 1045, 110, cl(u/2.7, 0, 1), u, k); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : 12 pastilles, les 2 dernières s'allument en maillots → MATCH COMPLET
const DATA_END = { card: (t) => {
  CAM = {x: 0, y: 6.5, z: -2, pit: .24, f: 1150, cy: 1050}; drawScene(t + 40, attente(t + 40, true)); const e = ease(cl(t/.4, 0, 1)); X.fillStyle = `rgba(3,20,10,${.74*e})`; X.fillRect(0, 0, W, H);
  for (let i = 0; i < 12; i++){ const c = i % 6, r = Math.floor(i/6), x = 165 + c*150, y = 280 + r*140, last = i >= 10, on = !last || t > .5 + (i - 10)*.25;
    X.save(); X.globalAlpha = on ? 1 : .3; X.fillStyle = last ? '#facc15' : '#22c55e'; X.beginPath(); X.moveTo(x - 50, y - 40); X.lineTo(x - 20, y - 55); X.lineTo(x + 20, y - 55); X.lineTo(x + 50, y - 40); X.lineTo(x + 40, y - 10); X.lineTo(x + 30, y - 15); X.lineTo(x + 30, y + 50); X.lineTo(x - 30, y + 50); X.lineTo(x - 30, y - 15); X.lineTo(x - 40, y - 10); X.closePath(); X.fill();
    X.fillStyle = '#0b1220'; X.font = '400 44px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(on ? String(i + 1) : '?', x, y + 8); X.restore(); }
  aText('MATCH COMPLET', 540, 560, 110, t > 1 ? '#facc15' : '#ffffff', cl((t - .8)/.3, 0, 1));
  aText('TAGUE LE POTE', 540, 720, 90, '#ffffff', cl((t - 1)/.3, 0, 1)); aText('QUI RÉPOND JAMAIS 👻👇', 540, 820, 66, '#facc15', cl((t - 1.1)/.3, 0, 1));
  const k = ease(cl((t - 1.2)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 75*k, 1070 - 160*k, 150*k, 160*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1.3)/.35, 0, 1); const lw = 640, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1090, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1280, '#16a34a', '#fff', cl((t - 1.4)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1385, '#facc15', '#111', cl((t - 1.5)/.3, 0, 1));
  badgeAt('⚽ IL TE MANQUE DES GARS ? APPUIE ICI', 1700, cl((t - 1.7)/.3, 0, 1)); } };
