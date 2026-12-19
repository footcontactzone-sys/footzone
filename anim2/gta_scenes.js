// « Il a lâché GTA pour FootZone » — depuis le 19 novembre il vit dans le jeu… jusqu'au message de minuit
const JOUEURS = Array.from({length: 10}, (_, i) => { const r = rnd(900 + i*13); return {id: 40 + i, x: -6 + r()*12, z: 11 + r()*12, ph: r()*6.28, sp: .7 + r()*.6}; });
function match(t){ return JOUEURS.map(j => ({id: j.id, x: cl(j.x + Math.sin(t*j.sp + j.ph)*2.2, -7.8, 7.8), z: cl(j.z + Math.cos(t*j.sp*.7 + j.ph)*1.4, 9, 27), mode: 'run', look: Math.sign(Math.cos(t*j.sp + j.ph)) || 1, mood: ['laugh', 'talk', 'surprised'][j.id % 3]})); }
const IL = {topType: 'sweat', top: '#7c3aed', pants: '#1f2937'};
function ily(o){ return who('ilyes', Object.assign({}, IL, o)); }
// chambre de gamer : néons violets, écran géant avec une ville au coucher de soleil, palmiers (aucun logo)
function chambre(t, nuit = 0){ const g = X.createLinearGradient(0, 0, 0, 1350); g.addColorStop(0, '#2e1065'); g.addColorStop(1, '#4c1d95'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  X.strokeStyle = `rgba(236,72,153,${.7 + .3*Math.sin(t*4)})`; X.lineWidth = 10; X.strokeRect(30, 220, 1020, 1100);
  // écran
  rr(140, 470, 800, 460, 18, '#050507'); X.save(); X.beginPath(); X.roundRect(158, 488, 764, 424, 8); X.clip(); X.translate(158, 488); jeu(764, 424, t); X.restore();
  // poster calendrier au mur
  X.fillStyle = '#3f3f46'; X.fillRect(0, 1320, W, 600); X.fillStyle = 'rgba(255,255,255,.04)'; for (let x = 0; x < W; x += 120) X.fillRect(x, 1320, 5, 600);
  // pizza + canettes
  rr(700, 1560, 240, 30, 6, '#d97706'); el(820, 1560, 110, 22, '#fbbf24'); for (let i = 0; i < 4; i++){ rr(140 + i*60, 1530 + (i % 2)*30, 40, 70, 8, ['#ef4444', '#22c55e', '#3b82f6', '#eab308'][i]); }
  if (nuit) { X.fillStyle = `rgba(2,4,20,${nuit})`; X.fillRect(0, 0, W, H); } }
function jeu(w, h, t){ const g = X.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#f472b6'); g.addColorStop(.55, '#fb923c'); g.addColorStop(1, '#1e1b4b'); X.fillStyle = g; X.fillRect(0, 0, w, h);
  X.fillStyle = '#fde047'; X.beginPath(); X.arc(w/2, h*.55, 90, Math.PI, 0); X.fill(); for (let i = 0; i < 6; i++){ X.fillStyle = '#f472b6'; X.fillRect(w/2 - 100, h*.55 - 70 + i*14, 200, 5); }
  for (let i = 0; i < 9; i++){ const bx = i*90 - (t*30 % 90), bh = 80 + (i*37) % 110; X.fillStyle = '#1e1b4b'; X.fillRect(bx, h*.62 - bh, 70, bh + 200); }
  const palm = (x, s) => { X.save(); X.translate(x, h*.85); X.scale(s, s); X.strokeStyle = '#0f0a1e'; X.lineWidth = 12; X.beginPath(); X.moveTo(0, 0); X.quadraticCurveTo(20, -120, 0, -230); X.stroke(); X.fillStyle = '#0f0a1e';
    for (let k = 0; k < 6; k++){ X.save(); X.translate(0, -230); X.rotate(-1.4 + k*.56); X.beginPath(); X.ellipse(60, 0, 70, 14, 0, 0, 7); X.fill(); X.restore(); } X.restore(); };
  palm(80, 1); palm(w - 90, .9); X.fillStyle = '#0f172a'; X.fillRect(0, h*.85, w, h*.15);
  // une voiture qui file
  const cx = (t*260) % (w + 200) - 100; rr(cx, h*.8, 120, 34, 10, '#22d3ee'); el(cx + 25, h*.8 + 36, 12, 12, '#111'); el(cx + 95, h*.8 + 36, 12, 12, '#111'); }
function manette(x, y, s, r = 0){ X.save(); X.translate(x, y); X.rotate(r); X.scale(s, s); X.fillStyle = '#111827'; X.beginPath(); X.ellipse(-60, 10, 60, 48, -.3, 0, 7); X.ellipse(60, 10, 60, 48, .3, 0, 7); X.fill(); rr(-80, -30, 160, 60, 26, '#111827');
  el(-55, -2, 14, 14, '#374151'); el(55, -10, 8, 8, '#22c55e'); el(72, 4, 8, 8, '#ef4444'); el(40, 4, 8, 8, '#3b82f6'); el(55, 18, 8, 8, '#eab308'); X.restore(); }
// calendrier : 19 novembre, et les jours barrés depuis
function cal19(u, x, y, s){ X.save(); X.translate(x, y); X.scale(s, s); rr(-260, -250, 520, 500, 28, '#f8fafc'); rr(-260, -250, 520, 110, 28, '#7c3aed'); X.fillStyle = '#7c3aed'; X.fillRect(-260, -170, 520, 30);
  X.fillStyle = '#fff'; X.font = '400 62px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('DEPUIS LE 19 NOV.', 0, -192);
  const n = Math.min(28, Math.floor(u*12)); for (let i = 0; i < 28; i++){ const cx = -210 + (i % 7)*70, cy = -100 + Math.floor(i/7)*80; X.fillStyle = '#0f172a'; X.font = '700 30px Inter'; X.fillText(19 + i > 30 ? 19 + i - 30 : 19 + i, cx, cy);
    if (i < n){ X.strokeStyle = '#ef4444'; X.lineWidth = 6; X.beginPath(); X.moveTo(cx - 22, cy - 22); X.lineTo(cx + 22, cy + 22); X.moveTo(cx + 22, cy - 22); X.lineTo(cx - 22, cy + 22); X.stroke(); } }
  X.restore(); }
function chat(u, t, x, y, s, M, titre){ X.save(); X.translate(x, y); X.scale(s, s);
  rr(-290, -560, 580, 1120, 70, '#0b0f19'); X.lineWidth = 6; X.strokeStyle = '#475569'; X.beginPath(); X.roundRect(-290, -560, 580, 1120, 70); X.stroke();
  rr(-262, -532, 524, 1064, 52, '#111827'); rr(-262, -532, 524, 130, 0, '#1f2937'); rr(-60, -522, 120, 26, 13, '#0b0f19');
  X.fillStyle = '#fff'; X.font = '800 30px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('Les potes du city ⚽', 0, -450); X.fillStyle = '#94a3b8'; X.font = '500 22px Inter'; X.fillText(titre, 0, -418);
  let yy = -360; for (const [t0, n, m, side, big] of M){ if (u < t0) break; const k = ease(cl((u - t0)/.18, 0, 1));
    if (n === 'VU'){ X.save(); X.globalAlpha = k; X.fillStyle = '#ef4444'; X.font = '800 30px Inter'; X.textAlign = 'right'; X.fillText(m, 240, yy + 6); X.restore(); yy += 60; continue; }
    X.font = big ? '900 40px Inter' : '600 28px Inter'; const w = Math.min(460, X.measureText(m).width + 44), bx = side ? 240 - w : -240, h = big ? 112 : 96;
    X.save(); X.globalAlpha = k; X.translate(0, (1 - k)*30); rr(bx, yy, w, h, 26, side ? '#16a34a' : '#334155'); X.fillStyle = side ? '#dcfce7' : '#facc15'; X.font = '800 20px Inter'; X.textAlign = 'left'; X.fillText(n, bx + 22, yy + 26);
    X.fillStyle = '#fff'; X.font = big ? '900 40px Inter' : '600 28px Inter'; X.fillText(m, bx + 22, yy + (big ? 74 : 64)); X.restore(); yy += h + 22; }
  X.restore(); }
function avatar(x, y, r, c, l){ X.fillStyle = c; X.beginPath(); X.arc(x, y, r, 0, 7); X.fill(); X.fillStyle = '#fff'; X.font = `800 ${r}px Inter`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(l, x, y + 2); }
function ecranLien(w, h, u){ X.fillStyle = '#0b0f14'; X.fillRect(0, 0, w, h); rr(20, 70, w - 40, 70, 35, '#1e293b'); X.fillStyle = '#e2e8f0'; X.font = '700 30px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🔒 footzone.app', w/2, 106);
  const k = ease(cl((u - .6)/.5, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, w/2 - 90, 330, 180, 190); X.drawImage(IMGS.word, w/2 - 200, 560, 400, 400*127/795); X.restore();
  const s = Math.min(10, u*3.2); rr(w/2 - 150, 760, 300, 90, 45, '#16a34a'); X.fillStyle = '#fff'; X.font = '900 44px Inter'; X.fillText(`⏱️ ${s.toFixed(0)} s`, w/2, 806);
  if (u > 3){ X.fillStyle = '#86efac'; X.font = '800 30px Inter'; X.fillText("T'es dedans ✅", w/2, 900); } }
function ecranCity(w, h, u, t){ if (u < 1.6){ appMap(w, h, t + 2, {zoom: .15*u, pin: u*2});
    if (u > .7){ const k = ease(cl((u - .7)/.3, 0, 1)); X.save(); X.globalAlpha = k; X.translate(0, (1 - k)*80); rr(16, h - 430, w - 32, 300, 28, 'rgba(15,23,42,.97)');
      X.fillStyle = '#fff'; X.font = '900 32px Inter'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.fillText('City stade du quartier', 44, h - 380); X.fillStyle = '#94a3b8'; X.font = '600 24px Inter'; X.fillText('City · gratuit · éclairé', 44, h - 340);
      X.fillStyle = '#4ade80'; X.font = '800 30px Inter'; X.fillText('✅ Samedi : aucun match prévu', 44, h - 285); rr(44, h - 240, w - 88, 72, 36, '#22c55e'); X.fillStyle = '#fff'; X.font = '900 30px Inter'; X.textAlign = 'center'; X.fillText('Créer un match ici', w/2, h - 203); X.restore(); } return; }
  X.fillStyle = '#0b0f14'; X.fillRect(0, 0, w, h); const v = u - 1.6, nj = Math.min(10, 6 + Math.floor(Math.max(0, v - 1)/.7));
  X.fillStyle = '#e2e8f0'; X.font = '800 34px Inter'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.fillText('Match créé ✅', 30, 100);
  rr(24, 150, w - 48, 450, 30, '#111827'); X.strokeStyle = '#22c55e'; X.lineWidth = 3; X.beginPath(); X.roundRect(24, 150, w - 48, 450, 30); X.stroke();
  X.fillStyle = '#facc15'; X.font = '800 24px Inter'; X.fillText('🎄 1ER JOUR DES VACANCES', 50, 195); X.fillStyle = '#fff'; X.font = '900 34px Inter'; X.fillText('City stade du quartier', 50, 245); X.fillStyle = '#cbd5e1'; X.font = '600 26px Inter'; X.fillText('Samedi · 15:00 · 10 joueurs', 50, 290);
  rr(50, 330, w - 100, 22, 11, '#1e293b'); rr(50, 330, (w - 100)*nj/10, 22, 11, '#22c55e'); X.fillStyle = nj < 10 ? '#facc15' : '#4ade80'; X.font = '900 38px Inter'; X.fillText(nj < 10 ? `Il manque ${10 - nj} joueur${10 - nj > 1 ? 's' : ''}` : 'Match complet ✅', 50, 400);
  const cols = ['#ef4444', '#3b82f6', '#a855f7', '#f97316', '#14b8a6', '#eab308', '#ec4899', '#22c55e', '#64748b', '#0ea5e9'], L = 'IKRSMYAOLN';
  for (let i = 0; i < nj; i++){ const k = i < 6 ? 1 : ease(cl((v - 1 - (i - 6)*.7)/.25, 0, 1)); X.save(); X.globalAlpha = k; avatar(80 + (i % 5)*80, 470 + Math.floor(i/5)*80, 32*k + .01, cols[i], L[i]); X.restore(); }
  if (v > 1){ const i = Math.min(3, Math.floor((v - 1)/.7)), nm = ['Rayan', 'Sofiane', 'Karim', 'Lina'][i]; notif(w, 650, `+1 ${nm} a rejoint ton match ⚽`, 'Samedi 15:00 · City stade du quartier', cl(((v - 1) % .7)/.15, 0, 1)); } }
const M1 = [[.1, 'Karim', 'on est 6 pour demain 😩', 1], [.9, 'Karim', 'il en manque 4 🙏', 1, 1], [1.8, 'Rayan', 'Ilyes t\'es mort ou quoi ?', 1], [2.6, 'Ilyes', 'j\'arrive 🔥', 0]];
const MY = (x, s) => 1700 - 8.75*s + 3.55*s; // hauteur des mains, bras ramenés devant
const SCENES = {
  // accroche : la manette tombe, il se lève
  hook: (u, t) => { chambre(t); toon(540, 1700 - 8.75*96, 96, ily({mood: u < .5 ? 'content' : 'surpris', look: 0, arms: u < .5 ? {l: .5, r: .5} : {l: 'up', r: 'up'}}), t);
    if (u < .5) manette(540, MY(540, 96), 1.05); else { const k = cl((u - .5)/.4, 0, 1); manette(560 + 140*k, 1290 + 400*k*k, 1.1, k*2.4); } },
  // pour de vrai : gros plan, il n'en revient pas lui-même
  vrai: (u, t) => { chambre(t); toon(540, 330, 140, ily({mood: 'dents', look: 0, arms: {l: 'point', r: 'hip'}}), t); manette(820, 1720, 1, 2.4); },
  // depuis le 19 novembre il vivait dans le jeu, zarma : les jours barrés
  depuis: (u, t) => { chambre(t, .35); X.fillStyle = 'rgba(8,4,24,.45)'; X.fillRect(0, 0, W, H); cal19(u, 540, 860, 1.05);
    toon(170, 1700 - 8.75*62, 62, ily({mood: 'triste', look: 1, arms: {l: .5, r: .5}}), t); manette(170, MY(170, 62), .5); },
  // minuit, dans le groupe : on est six, il en manque quatre
  groupe: (u, t) => { chambre(t, .55); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H); chat(u, t, 540, 1010, 1, M1, '00:00 · 7 membres');
    X.save(); X.fillStyle = '#0f172a'; X.beginPath(); X.roundRect(360, 150, 360, 120, 30); X.fill(); X.fillStyle = '#a78bfa'; X.font = '400 90px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🌙 00:00', 540, 212); X.restore(); },
  // dans FootZone : le city est libre samedi, il crée le match
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.55)'; X.fillRect(0, 0, W, H);
    phoneFrame(540, 1000, 600, 1220, -.02, (w, h) => ecranCity(w, h, u, t)); },
  lien: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, match(t)); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H);
    phoneFrame(540, 1000, 600, 1220, .02, (w, h) => ecranLien(w, h, u)); },
  // ton pote… toujours dans le jeu
  pote: (u, t) => { chambre(t); toon(540, 1700 - 8.75*96, 96, who('rayan', {topType: 'sweat', top: '#111827', pants: '#374151', mood: 'rire', look: 0, arms: {l: .5, r: .5}}), t); manette(540, MY(540, 96), 1.05);
    if (u > .9){ const k = ease(cl((u - .9)/.3, 0, 1)); X.save(); X.globalAlpha = k; rr(150, 260, 780, 140, 34, 'rgba(15,23,42,.95)'); X.fillStyle = '#22c55e'; X.font = '800 28px Inter'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.fillText('FOOTZONE · maintenant', 190, 305);
      X.fillStyle = '#fff'; X.font = '800 34px Inter'; X.fillText('⚽ Ilyes t\'a invité au match de samedi', 190, 360); X.restore(); } },
};
SCENES.appli.appli = true; SCENES.lien.appli = true;
// affiche de fin inédite : la manette barrée, les crampons à la place
const DATA_END = { card: (t) => {
  CAM = {x: 0, y: 6.5, z: -2, pit: .24, f: 1150, cy: 1050}; drawScene(t + 40, match(t + 40)); const e = ease(cl(t/.4, 0, 1)); X.fillStyle = `rgba(20,6,40,${.72*e})`; X.fillRect(0, 0, W, H);
  const s = ease(cl((t - .05)/.35, 0, 1)); X.save(); X.globalAlpha = s; manette(330, 420, 1.6*s + .01, -.2); X.restore();
  const k2 = ease(cl((t - .35)/.25, 0, 1)); if (k2 > 0){ X.save(); X.globalAlpha = k2; X.strokeStyle = '#ef4444'; X.lineWidth = 18; X.lineCap = 'round'; X.beginPath(); X.moveTo(190, 300); X.lineTo(190 + 280*k2, 300 + 240*k2); X.stroke(); X.restore(); }
  aText('➜', 540, 420, 120, '#ffffff', cl((t - .45)/.25, 0, 1)); const k3 = ease(cl((t - .5)/.35, 0, 1)); if (k3 > 0){ X.save(); X.globalAlpha = k3; bootSide(780, 450, 110*k3 + .01, 1, '#22c55e', true); X.restore(); soccer(800, 300, 70*k3 + .01, t*3); }
  aText('TAGUE TON POTE', 540, 720, 90, '#ffffff', cl((t - .6)/.3, 0, 1)); aText('BLOQUÉ À VICE CITY 🎮👇', 540, 820, 66, '#facc15', cl((t - .7)/.3, 0, 1));
  const k = ease(cl((t - .8)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 75*k, 1060 - 160*k, 150*k, 160*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1)/.35, 0, 1); const lw = 640, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1080, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1270, '#16a34a', '#fff', cl((t - 1.2)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1375, '#facc15', '#111', cl((t - 1.35)/.3, 0, 1));
  badgeAt('🎄 SAMEDI, 1ER JOUR DES VACANCES', 1700, cl((t - 1.6)/.3, 0, 1)); } };
