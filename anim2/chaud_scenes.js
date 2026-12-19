function salon(t, tv){ const g = X.createLinearGradient(0, 0, 0, 1350); g.addColorStop(0, '#7c5a3c'); g.addColorStop(1, '#a47b55'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  // fenêtre : immeubles + pluie fine
  rr(60, 250, 300, 520, 10, '#7dd3fc'); X.fillStyle = '#fde68a'; X.beginPath(); X.arc(290, 330, 40, 0, 7); X.fill(); for (let b = 0; b < 3; b++){ const bx = 75 + b*95, bh = 240 + (b % 2)*130; rr(bx, 770 - bh, 80, bh, 4, '#1f2937'); for (let r = 0; r < 6; r++) for (let c = 0; c < 2; c++){ X.fillStyle = rnd(b*40 + r*5 + c)() > .5 ? '#bae6fd' : '#1e3a8a'; X.fillRect(bx + 12 + c*34, 770 - bh + 18 + r*36, 20, 22); } }
  X.strokeStyle = 'rgba(186,230,253,0)'; X.lineWidth = 2; for (let i = 0; i < 0; i++){ const x = 60 + (i*37 + t*40) % 300, y = 250 + (i*91 + t*700) % 520; X.beginPath(); X.moveTo(x, y); X.lineTo(x - 5, y + 22); X.stroke(); }
  X.strokeStyle = '#e5e7eb'; X.lineWidth = 14; X.strokeRect(60, 250, 300, 520); X.lineWidth = 7; X.beginPath(); X.moveTo(210, 250); X.lineTo(210, 770); X.stroke();
  // guirlande
  for (let i = 0; i < 14; i++){ const x = 40 + i*75, y = 200 + 26*Math.sin(i*.9); X.fillStyle = ['#f87171', '#facc15', '#4ade80', '#60a5fa'][i % 4]; X.globalAlpha = .55 + .45*Math.sin(t*5 + i); X.beginPath(); X.arc(x, y, 10, 0, 7); X.fill(); } X.globalAlpha = 1;
  // télé
  rr(420, 480, 600, 380, 16, '#0b0b0f'); X.save(); X.beginPath(); X.roundRect(436, 496, 568, 348, 8); X.clip(); X.translate(436, 496); tv(568, 348, t); X.restore();
  // sol + canapé
  X.fillStyle = '#4b3423'; X.fillRect(0, 1350, W, 570); X.fillStyle = 'rgba(255,255,255,.05)'; for (let x = 0; x < W; x += 140) X.fillRect(x, 1350, 6, 570);
  rr(60, 1000, 960, 200, 60, '#166534'); rr(40, 1130, 1000, 250, 50, '#15803d'); rr(10, 1060, 120, 320, 50, '#166534'); rr(950, 1060, 120, 320, 50, '#166534');
  X.fillStyle = 'rgba(251,191,36,.06)'; X.fillRect(0, 0, W, H); }
// « Vacances et rien à faire » — Chaud ce soir : à 6 dans ta ville, tout le monde reçoit la notif
const JOUEURS = Array.from({length: 10}, (_, i) => { const r = rnd(1200 + i*7); return {id: 50 + i, x: -6 + r()*12, z: 11 + r()*12, ph: r()*6.28, sp: .7 + r()*.6}; });
function match(t){ return JOUEURS.map(j => ({id: j.id, x: cl(j.x + Math.sin(t*j.sp + j.ph)*2.2, -7.8, 7.8), z: cl(j.z + Math.cos(t*j.sp*.7 + j.ph)*1.4, 9, 27), mode: 'run', look: Math.sign(Math.cos(t*j.sp + j.ph)) || 1, mood: ['laugh', 'talk', 'surprised'][j.id % 3]})); }
const KA = {topType: 'sweat', top: '#b91c1c', pants: '#334155'};
function kar(o){ return who('karim', Object.assign({}, KA, o)); }
// télé : vacances jour 1, l'horloge qui avance au ralenti
function tvEnnui(w, h, t){ X.fillStyle = '#111827'; X.fillRect(0, 0, w, h); X.fillStyle = '#facc15'; X.font = '400 50px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🎄 VACANCES · JOUR 1', w/2, 70);
  X.fillStyle = '#fff'; X.font = '400 150px Anton'; const m = 32 + Math.floor(t*.6) % 10; X.fillText(`14:${m}`, w/2, 200); X.fillStyle = '#94a3b8'; X.font = '700 34px Inter'; X.fillText('toujours rien à faire… 😴', w/2, 300); }
// notif de groupe FootZone : 6 joueurs chauds
function notifChaud(y, a, txt = '🔥 6 joueurs chauds à Lyon ce soir', sous = 'Le match se lance : rejoins-les au city ⚽'){ if (a <= 0) return; X.save(); X.globalAlpha = a; X.translate(0, (1 - a)*-60);
  rr(70, y, 940, 160, 40, 'rgba(15,23,42,.96)'); X.drawImage(IMGS.pin, 100, y + 30, 90, 96); X.fillStyle = '#22c55e'; X.font = '800 28px Inter'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.fillText('FOOTZONE · maintenant', 210, y + 45);
  X.fillStyle = '#fff'; X.font = '800 38px Inter'; X.fillText(txt, 210, y + 92); X.fillStyle = '#cbd5e1'; X.font = '600 28px Inter'; X.fillText(sous, 210, y + 132); X.restore(); }
const SCENES = {
  // accroche : vacances, canapé, rien à faire
  hook: (u, t) => { salon(t, tvEnnui); toon(540, 1700 - 8.75*96, 96, kar({mood: u < 1.2 ? 'triste' : 'surpris', look: 0, arms: {l: 'shrug', r: 'shrug'}}), t); },
  // la vraie appli : Chaud ce soir → « Je suis chaud »
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#b91c1c'); phoneKey(); },
  // à 6, tout le monde reçoit la notif et ça part au city
  city: (u, t) => { CAM = {x: Math.sin(u*.5)*.8, y: 2.1, z: 4.2, pit: .06, f: 1300, cy: 1080}; drawScene(t, match(t)); const ph = (t/1.2) % 1, p = P(-2 + ph*4, .4 + Math.sin(ph*Math.PI)*1.2, 12); if (p) soccer(p[0], p[1], 32, t*7);
    notifChaud(250, ease(cl(u/.25, 0, 1))); },
  // pas besoin de télécharger : le lien
  lien: (u, t) => { CAM = {x: 0, y: 6.5, z: -1, pit: .22, f: 1150, cy: 1050}; drawScene(t, match(t)); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H);
    const k = ease(cl(u/.3, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 90, 520, 180, 192); const lw = 620, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 740, lw, lh); X.restore();
    const s = Math.min(10, u*3.6); rr(390, 900, 300, 96, 48, '#16a34a'); X.fillStyle = '#fff'; X.font = '900 48px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(`⏱️ ${s.toFixed(0)} s`, 540, 949); },
  // le pote qui s'ennuie reçoit la notif
  pote: (u, t) => { salon(t, tvEnnui); toon(540, 1700 - 8.75*96, 96, who('rayan', {topType: 'sweat', top: '#0f766e', pants: '#374151', mood: u < .6 ? 'triste' : 'surpris', look: 0, arms: {l: 'down', r: 'phone'}}), t);
    notifChaud(250, ease(cl((u - .5)/.3, 0, 1)), '🔥 Karim t\'a chauffé pour ce soir', 'Plus que 1 joueur et le match se lance ⚽'); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : le compteur de flammes qui se remplit jusqu'à 6
const DATA_END = { card: (t) => {
  CAM = {x: 0, y: 6.5, z: -2, pit: .24, f: 1150, cy: 1050}; drawScene(t + 40, match(t + 40)); const e = ease(cl(t/.4, 0, 1)); X.fillStyle = `rgba(30,8,4,${.72*e})`; X.fillRect(0, 0, W, H);
  const n = Math.min(6, Math.floor(t/.12)); for (let i = 0; i < 6; i++){ const x = 165 + i*150, on = i < n; X.save(); X.globalAlpha = on ? 1 : .25; X.font = '110px serif'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🔥', x, 330 + (on ? -8*Math.sin(t*6 + i) : 0)); X.restore(); }
  aText(`${n}/6 CHAUDS`, 540, 500, 110, n >= 6 ? '#facc15' : '#ffffff', cl(t/.3, 0, 1));
  aText('TAGUE LE POTE', 540, 700, 90, '#ffffff', cl((t - .6)/.3, 0, 1)); aText('QUI S\'ENNUIE 😴👇', 540, 800, 70, '#facc15', cl((t - .7)/.3, 0, 1));
  const k = ease(cl((t - .8)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 75*k, 1060 - 160*k, 150*k, 160*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1)/.35, 0, 1); const lw = 640, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1080, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1270, '#16a34a', '#fff', cl((t - 1.2)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1375, '#facc15', '#111', cl((t - 1.35)/.3, 0, 1));
  badgeAt('🔥 CHAUD CE SOIR ? APPUIE ICI', 1700, cl((t - 1.6)/.3, 0, 1)); } };
