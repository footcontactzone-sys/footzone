// « Plus de Ligue 1 jusqu'au 2 janvier » — trêve : on joue nous-mêmes au city, même sous la bruine
const JOUEURS = Array.from({length: 10}, (_, i) => { const r = rnd(700 + i*9); return {id: 30 + i, x: -6 + r()*12, z: 11 + r()*12, ph: r()*6.28, sp: .7 + r()*.6}; });
function match(t){ return JOUEURS.map(j => ({id: j.id, x: cl(j.x + Math.sin(t*j.sp + j.ph)*2.2, -7.8, 7.8), z: cl(j.z + Math.cos(t*j.sp*.7 + j.ph)*1.4, 9, 27), mode: 'run', look: Math.sign(Math.cos(t*j.sp + j.ph)) || 1, mood: ['laugh', 'talk', 'surprised'][j.id % 3]})); }
const SO = {topType: 'sweat', top: '#1e3a8a', pants: '#334155'};
function sof(o){ return who('sofiane', Object.assign({}, SO, o)); }
// salon d'hiver : fenêtre avec la bruine, guirlande, grande télé au centre
function salon(t, tv){ const g = X.createLinearGradient(0, 0, 0, 1350); g.addColorStop(0, '#1f2a37'); g.addColorStop(1, '#334155'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  // fenêtre : immeubles + pluie fine
  rr(60, 250, 300, 520, 10, '#0b1220'); for (let b = 0; b < 3; b++){ const bx = 75 + b*95, bh = 240 + (b % 2)*130; rr(bx, 770 - bh, 80, bh, 4, '#1f2937'); for (let r = 0; r < 6; r++) for (let c = 0; c < 2; c++){ X.fillStyle = rnd(b*40 + r*5 + c)() > .5 ? '#fbbf24' : '#111827'; X.fillRect(bx + 12 + c*34, 770 - bh + 18 + r*36, 20, 22); } }
  X.strokeStyle = 'rgba(186,230,253,.45)'; X.lineWidth = 2; for (let i = 0; i < 40; i++){ const x = 60 + (i*37 + t*40) % 300, y = 250 + (i*91 + t*700) % 520; X.beginPath(); X.moveTo(x, y); X.lineTo(x - 5, y + 22); X.stroke(); }
  X.strokeStyle = '#e5e7eb'; X.lineWidth = 14; X.strokeRect(60, 250, 300, 520); X.lineWidth = 7; X.beginPath(); X.moveTo(210, 250); X.lineTo(210, 770); X.stroke();
  // guirlande
  for (let i = 0; i < 14; i++){ const x = 40 + i*75, y = 200 + 26*Math.sin(i*.9); X.fillStyle = ['#f87171', '#facc15', '#4ade80', '#60a5fa'][i % 4]; X.globalAlpha = .55 + .45*Math.sin(t*5 + i); X.beginPath(); X.arc(x, y, 10, 0, 7); X.fill(); } X.globalAlpha = 1;
  // télé
  rr(420, 480, 600, 380, 16, '#0b0b0f'); X.save(); X.beginPath(); X.roundRect(436, 496, 568, 348, 8); X.clip(); X.translate(436, 496); tv(568, 348, t); X.restore();
  // sol + canapé
  X.fillStyle = '#4b3423'; X.fillRect(0, 1350, W, 570); X.fillStyle = 'rgba(255,255,255,.05)'; for (let x = 0; x < W; x += 140) X.fillRect(x, 1350, 6, 570);
  rr(60, 1000, 960, 200, 60, '#475569'); rr(40, 1130, 1000, 250, 50, '#64748b'); rr(10, 1060, 120, 320, 50, '#475569'); rr(950, 1060, 120, 320, 50, '#475569');
  X.fillStyle = 'rgba(96,165,250,.12)'; X.fillRect(0, 0, W, H); }
// écrans de télé
function tvPasDeMatch(w, h, t){ X.fillStyle = '#0f172a'; X.fillRect(0, 0, w, h); X.fillStyle = '#1e293b'; X.fillRect(0, 0, w, 60); X.fillStyle = '#e2e8f0'; X.font = '800 28px Inter'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.fillText('PROGRAMME FOOT', 20, 31);
  X.fillStyle = '#ef4444'; X.font = '400 92px Anton'; X.textAlign = 'center'; X.fillText('AUCUN MATCH', w/2, 150); X.fillStyle = '#facc15'; X.font = '400 60px Anton'; X.fillText('REPRISE : 2 JANVIER', w/2, 245);
  X.fillStyle = 'rgba(255,255,255,.06)'; for (let i = 0; i < 30; i++) X.fillRect((i*53 + t*300) % w, (i*37) % h, 40, 2); }
function tvNeige(w, h, t){ const r = rnd(Math.floor(t*20)); for (let y = 0; y < h; y += 6) for (let x = 0; x < w; x += 6){ const v = Math.floor(r()*200); X.fillStyle = `rgb(${v},${v},${v})`; X.fillRect(x, y, 6, 6); }
  X.fillStyle = 'rgba(0,0,0,.7)'; X.fillRect(0, h/2 - 50, w, 100); X.fillStyle = '#fff'; X.font = '400 64px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('PAS DE SIGNAL… 📺', w/2, h/2 + 4); }
// calendrier qui s'effeuille : 21 jours sans foot
function calendrier(u, x, y, s){ X.save(); X.translate(x, y); X.scale(s, s); const n = Math.max(1, 21 - Math.floor(u*6));
  rr(-230, -260, 460, 520, 30, '#f8fafc'); rr(-230, -260, 460, 120, 30, '#dc2626'); X.fillStyle = '#dc2626'; X.fillRect(-230, -170, 460, 30);
  X.fillStyle = '#fff'; X.font = '400 64px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('SANS LIGUE 1', 0, -198);
  X.fillStyle = '#0f172a'; X.font = '400 230px Anton'; X.fillText(n, 0, 40); X.fillStyle = '#64748b'; X.font = '800 44px Inter'; X.fillText('JOURS', 0, 200);
  const fl = (u*6) % 1; if (u*6 < 20){ X.save(); X.globalAlpha = 1 - fl; X.translate(0, -140); X.rotate(-fl*1.2); rr(-230, 0, 460, 400, 20, '#e2e8f0'); X.restore(); }
  X.restore(); }
// pluie fine sur le city
function bruine(t, a = 1){ X.save(); X.globalAlpha = a; X.strokeStyle = 'rgba(203,213,225,.55)'; X.lineWidth = 3; for (let i = 0; i < 160; i++){ const x = (i*67 + t*60) % (W + 100) - 50, y = (i*131 + t*1400) % (H + 100) - 50; X.beginPath(); X.moveTo(x, y); X.lineTo(x - 8, y + 36); X.stroke(); }
  X.fillStyle = 'rgba(148,163,184,.12)'; X.fillRect(0, 0, W, H); X.restore(); }
/* ---------- écrans FootZone dessinés dans le téléphone ---------- */
function avatar(x, y, r, c, l){ X.fillStyle = c; X.beginPath(); X.arc(x, y, r, 0, 7); X.fill(); X.fillStyle = '#fff'; X.font = `800 ${r}px Inter`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(l, x, y + 2); }
function ecranMatch(w, h, u){ X.fillStyle = '#0b0f14'; X.fillRect(0, 0, w, h);
  X.fillStyle = '#e2e8f0'; X.font = '800 34px Inter'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.fillText(u < 1.8 ? 'Nouveau match' : 'Matchs', 30, 100);
  if (u < 1.8){ const f = (lab, val, y, on) => { X.fillStyle = '#94a3b8'; X.font = '600 22px Inter'; X.fillText(lab, 30, y); rr(30, y + 18, w - 60, 66, 16, on ? '#14532d' : '#1e293b'); X.fillStyle = '#fff'; X.font = '700 28px Inter'; X.fillText(val, 52, y + 52); };
    f('Terrain', '📍 City stade du quartier', 190, u > .2); f('Date et heure', '📅 Samedi · 15:00', 320, u > .5); f('Joueurs au total', '👥 10', 450, u > .8);
    const p = u > 1.25 ? .94 : 1; X.save(); X.translate(w/2, 640); X.scale(p, p); rr(-(w - 60)/2, -40, w - 60, 80, 40, '#22c55e'); X.fillStyle = '#fff'; X.font = '900 32px Inter'; X.textAlign = 'center'; X.fillText('Créer le match', 0, 2); X.restore();
    if (u > 1.25){ X.fillStyle = 'rgba(255,255,255,.35)'; X.beginPath(); X.arc(w/2 + 80, 650, 40*(1 + (u - 1.25)*3), 0, 7); X.fill(); } return; }
  const v = u - 1.8, nj = Math.min(10, 7 + Math.floor(Math.max(0, v - .9)/.8)); rr(24, 150, w - 48, 470, 30, '#111827'); X.strokeStyle = '#22c55e'; X.lineWidth = 3; X.beginPath(); X.roundRect(24, 150, w - 48, 470, 30); X.stroke();
  X.fillStyle = '#86efac'; X.font = '800 24px Inter'; X.textAlign = 'left'; X.fillText('⚽ MATCH OUVERT', 50, 195); X.fillStyle = '#fff'; X.font = '900 34px Inter'; X.fillText('City stade du quartier', 50, 245); X.fillStyle = '#cbd5e1'; X.font = '600 26px Inter'; X.fillText('Samedi · 15:00 · Tous niveaux', 50, 290);
  rr(50, 330, w - 100, 22, 11, '#1e293b'); rr(50, 330, (w - 100)*nj/10, 22, 11, '#22c55e');
  X.fillStyle = nj < 10 ? '#facc15' : '#4ade80'; X.font = '900 38px Inter'; X.fillText(nj < 10 ? `Il manque ${10 - nj} joueur${10 - nj > 1 ? 's' : ''}` : 'Match complet ✅', 50, 400);
  const cols = ['#ef4444', '#3b82f6', '#a855f7', '#f97316', '#14b8a6', '#eab308', '#ec4899', '#22c55e', '#64748b', '#0ea5e9'], L = 'KRSMYIAOLN';
  for (let i = 0; i < nj; i++){ const k = i < 7 ? 1 : ease(cl((v - .9 - (i - 7)*.8)/.25, 0, 1)); X.save(); X.globalAlpha = k; avatar(80 + (i % 5)*80, 470 + Math.floor(i/5)*80, 32*k + .01, cols[i], L[i]); X.restore(); }
  if (v > .9){ const i = Math.min(2, Math.floor((v - .9)/.8)), nm = ['Rayan', 'Ilyes', 'Karim'][i], a = cl(((v - .9) % .8)/.15, 0, 1); notif(w, 680, `+1 ${nm} a rejoint ton match ⚽`, 'Il habite à 800 m du city', a); } }
function ecranLien(w, h, u){ X.fillStyle = '#0b0f14'; X.fillRect(0, 0, w, h); rr(20, 70, w - 40, 70, 35, '#1e293b'); X.fillStyle = '#e2e8f0'; X.font = '700 30px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('🔒 footzone.app', w/2, 106);
  const k = ease(cl((u - .6)/.5, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, w/2 - 90, 330, 180, 190); X.drawImage(IMGS.word, w/2 - 200, 560, 400, 400*127/795); X.restore();
  const s = Math.min(10, u*3.2); rr(w/2 - 150, 760, 300, 90, 45, '#16a34a'); X.fillStyle = '#fff'; X.font = '900 44px Inter'; X.fillText(`⏱️ ${s.toFixed(0)} s`, w/2, 806);
  if (u > 3){ X.fillStyle = '#86efac'; X.font = '800 30px Inter'; X.fillText("T'es dedans ✅", w/2, 900); } }
const SCENES = {
  // accroche : la télé annonce qu'il n'y a plus de match
  hook: (u, t) => { salon(t, tvPasDeMatch); toon(540, 1700 - 8.75*96, 96, sof({mood: u < 1 ? 'surpris' : 'triste', look: 0, arms: {l: 'shrug', r: 'shrug'}}), t); },
  // trois semaines… le calendrier s'effeuille, miskine
  tele: (u, t) => { salon(t, tvNeige); X.fillStyle = 'rgba(8,10,24,.55)'; X.fillRect(0, 0, W, H); calendrier(u, 540, 860, 1.15 + .04*Math.sin(t*3));
    toon(860, 1700 - 8.75*70, 70, sof({mood: 'triste', look: -1}), t); },
  // alors on joue nous-mêmes : direction le city
  city: (u, t) => { CAM = {x: Math.sin(u*.5)*.8, y: 2.1, z: 4.2, pit: .06, f: 1300, cy: 1080}; drawScene(t, match(t)); const ph = (t/1.2) % 1, p = P(-2 + ph*4, .4 + Math.sin(ph*Math.PI)*1.2, 12); if (p) soccer(p[0], p[1], 32, t*7); },
  // dans l'appli : créer le match, il manque 3 joueurs, les gars du coin rejoignent
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.55)'; X.fillRect(0, 0, W, H);
    phoneFrame(540, 1000, 600, 1220, -.02, (w, h) => ecranMatch(w, h, u)); },
  // même sous la bruine, wallah
  bruine: (u, t) => { CAM = {x: Math.sin(u*.6)*.5, y: 1.8, z: 5, pit: .04, f: 1400, cy: 1060}; drawScene(t, match(t)); bruine(t);
    const ph = (t/1.1) % 1, p = P(-1.5 + ph*3, .3 + Math.sin(ph*Math.PI)*.9, 11); if (p) soccer(p[0], p[1], 34, t*8); },
  // pas besoin de télécharger : le lien, et t'es dedans en 10 s
  lien: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, match(t)); bruine(t, .6); X.fillStyle = 'rgba(5,8,20,.5)'; X.fillRect(0, 0, W, H);
    phoneFrame(540, 1000, 600, 1220, .02, (w, h) => ecranLien(w, h, u)); },
  // ton pote qui regarde le foot mais joue jamais : toujours sur le canapé devant la neige
  pote: (u, t) => { salon(t, tvNeige); toon(540, 1700 - 8.75*96, 96, sof({mood: u < 1 ? 'content' : 'surpris', look: 0, arms: {l: 'down', r: 'phone'}}), t);
    if (u > .9){ const k = ease(cl((u - .9)/.3, 0, 1)); X.save(); X.globalAlpha = k; rr(150, 230, 780, 140, 34, 'rgba(15,23,42,.95)'); X.fillStyle = '#22c55e'; X.font = '800 28px Inter'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.fillText('FOOTZONE · maintenant', 190, 275);
      X.fillStyle = '#fff'; X.font = '800 34px Inter'; X.fillText('⚽ Ton pote t\'a invité au match de samedi', 190, 330); X.restore(); } },
};
SCENES.appli.appli = true; SCENES.lien.appli = true;
// affiche de fin inédite : la page « 2 JANVIER » du calendrier, tamponnée « EN ATTENDANT, ON JOUE »
const DATA_END = { card: (t) => {
  CAM = {x: 0, y: 6.5, z: -2, pit: .24, f: 1150, cy: 1050}; drawScene(t + 40, match(t + 40)); bruine(t, .5); const e = ease(cl(t/.4, 0, 1)); X.fillStyle = `rgba(6,10,34,${.7*e})`; X.fillRect(0, 0, W, H);
  const s = ease(cl((t - .05)/.35, 0, 1)); X.save(); X.globalAlpha = s; X.translate(540, 400); X.rotate(-.04); X.scale(.6 + .4*s, .6 + .4*s); rr(-200, -190, 400, 380, 28, '#f8fafc'); rr(-200, -190, 400, 100, 28, '#dc2626'); X.fillStyle = '#dc2626'; X.fillRect(-200, -110, 400, 20);
    X.fillStyle = '#fff'; X.font = '400 56px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('JANVIER', 0, -138); X.fillStyle = '#0f172a'; X.font = '400 200px Anton'; X.fillText('2', 0, 60); X.restore();
  const k2 = ease(cl((t - .4)/.3, 0, 1)); if (k2 > 0){ X.save(); X.translate(560, 470); X.rotate(-.18); X.scale(1 + 1.4*(1 - k2), 1 + 1.4*(1 - k2)); X.globalAlpha = k2; X.strokeStyle = '#22c55e'; X.lineWidth = 12; X.beginPath(); X.roundRect(-330, -62, 660, 124, 24); X.stroke();
    X.fillStyle = '#22c55e'; X.font = '400 72px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('EN ATTENDANT, ON JOUE ⚽', 0, 4); X.restore(); }
  aText('TAGUE TON POTE', 540, 720, 90, '#ffffff', cl((t - .6)/.3, 0, 1)); aText('DU CANAPÉ 🛋️👇', 540, 820, 70, '#facc15', cl((t - .7)/.3, 0, 1));
  const k = ease(cl((t - .8)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 75*k, 1060 - 160*k, 150*k, 160*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1)/.35, 0, 1); const lw = 640, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1080, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1270, '#16a34a', '#fff', cl((t - 1.2)/.3, 0, 1)); p('PAS BESOIN DE TÉLÉCHARGER ⚡', 1375, '#facc15', '#111', cl((t - 1.35)/.3, 0, 1));
  badgeAt('📺 PAS DE LIGUE 1 ? CRÉE TON MATCH', 1700, cl((t - 1.6)/.3, 0, 1)); } };
