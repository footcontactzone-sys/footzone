// Blindé 6 : samedi soir, 1 degré... et le city est quand même blindé. Tout fabriqué (décor 3D + persos détaillés)
const CROWD = Array.from({length: 30}, (_, i) => { const r = rnd(900 + i*11); return {id: i + 1, x: -7.5 + r()*15, z: 6 + r()*21, ph: r()*6.28, sp: .6 + r()*.9, ax: 1.5 + r()*3, az: .8 + r()*2}; });
function crowdActors(t, dz = 0){ return CROWD.map(c => { const x = cl(c.x + Math.sin(t*c.sp + c.ph)*c.ax, -8.3, 8.3), z = cl(c.z + Math.cos(t*c.sp*.8 + c.ph)*c.az + dz, 4, 28.5);
  return {id: c.id, x, z, mode: 'run', look: Math.sign(Math.cos(t*c.sp + c.ph)) || 1, mood: ['laugh', 'angry', 'talk', 'surprised'][c.id % 4]}; }); }
function queueActors(n = 7){ return Array.from({length: n}, (_, i) => ({id: 31 + i, x: 8.6 - (i % 2)*.4, z: 9 + i*1.3, mood: i % 3 ? 'serious' : 'angry', look: -1})); }
function headScreen(x, z){ const p = P(x, 1.75, z); return [p[0], p[1]]; }
function floorShadow(x, y, w){ X.fillStyle = 'rgba(0,0,0,.35)'; X.beginPath(); X.ellipse(x, y, w, w*.18, 0, 0, 7); X.fill(); }
function flash(x, y, k){ if (k <= 0) return; X.save(); X.globalAlpha = k; const g = X.createRadialGradient(x, y, 0, x, y, 420); g.addColorStop(0, 'rgba(255,255,255,.95)'); g.addColorStop(1, 'rgba(255,255,255,0)'); X.fillStyle = g; X.fillRect(0, 0, W, H); X.restore(); }
// froid : neige fondue qui tombe, teinte bleue, buée qui sort de la bouche
const FLK = Array.from({length: 140}, (_, i) => { const r = rnd(3000 + i); return {x: r()*1080, y: r()*1920, s: 2 + r()*5, v: 60 + r()*120, w: r()*6.28}; });
function snow(t, a = 1){ X.save(); X.globalAlpha = .75*a; X.fillStyle = '#e0f2fe'; for (const f of FLK){ const y = (f.y + t*f.v) % 1960 - 20, x = (f.x + Math.sin(t*1.3 + f.w)*25 + 1080) % 1080; X.beginPath(); X.arc(x, y, f.s, 0, 7); X.fill(); } X.restore(); }
function cold(a = .16){ X.fillStyle = `rgba(120,170,255,${a})`; X.fillRect(0, 0, W, H); }
function breath(x, y, t, s = 1, dir = 1){ const ph = (t*.9) % 1; X.save(); X.globalAlpha = .55*(1 - ph); X.fillStyle = '#f1f5f9'; for (let i = 0; i < 3; i++){ X.beginPath(); X.arc(x + dir*(20 + ph*90 + i*26)*s, y - (ph*30 + i*8)*s, (14 + ph*30 + i*6)*s, 0, 7); X.fill(); } X.restore(); }
function mouth(x, z){ const p = P(x, 1.62, z); return p ? [p[0], p[1], p[2]] : [0, 0, 1]; }
function thermo(x, y, s, t){ X.save(); X.translate(x, y); X.scale(s, s); rr(-34, -230, 68, 260, 34, '#f8fafc'); el(0, 40, 58, 58, '#f8fafc'); rr(-18, -210, 36, 240, 18, '#cbd5e1'); el(0, 40, 42, 42, '#3b82f6');
  rr(-18, -40 + 6*Math.sin(t*3), 36, 80, 14, '#3b82f6'); X.fillStyle = '#0f172a'; X.font = '400 92px Anton'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.fillText('1°C', 80, -60); X.restore(); }
function bonnetObj(x, y, s, rot){ X.save(); X.translate(x, y); X.rotate(rot); X.scale(s, s); X.fillStyle = '#b91c1c'; X.beginPath(); X.moveTo(-1, .4); X.quadraticCurveTo(-1.05, -.9, 0, -.95); X.quadraticCurveTo(1.05, -.9, 1, .4); X.closePath(); X.fill();
  rr(-1.08, .2, 2.16, .42, .16, '#991b1b'); el(0, -1.05, .3, .28, '#f8fafc'); X.restore(); }
// Karim habillé chaudement (sweat + jogging) pour ce soir
const KW = {topType: 'sweat', pants: '#1f2937'};
function karim(o){ return who('karim', Object.assign({}, KW, o)); }
const GK = {skin: '#4a2a17', hair: 'tresses', hc: '#0d0d0d', beard: 'barbe', topType: 'doudoune', top: '#1e293b', pants: '#334155', seed: 5};
const CLQ = {skin: SK.mat, hair: 'taper', curl: true, hc: '#2b1a10', beard: 'moustache', topType: 'sweat', top: '#7c3aed', pants: '#6b7280', claquettes: true, seed: 8};
const BNT = {skin: '#7a4a2c', hair: 'degrade', hc: '#1a1a1a', beard: 'bouc', topType: 'sweat', top: '#0f766e', pants: '#111827', seed: 9};
const BNT2 = {skin: SK.clair, hair: 'casquette', cap: '#111827', hc: '#111', beard: 'barbe', topType: 'sweat', top: '#a16207', pants: '#374151', seed: 10};
const SCENES = {
  // accroche : Karim en gros plan qui grelotte, buée... puis on découvre le city blindé
  hook: (u, t) => { const rv = 2.6, k = ease(cl((u - rv)/.5, 0, 1));
    CAM = {x: 0, y: 1.5 + k*3.5, z: 6.4 - k*6, pit: .03 + k*.14, f: 1500 - k*300, cy: 1020}; drawScene(t, crowdActors(t).filter(a => a.z > 11 || k > .5)); cold();
    const sh = u < rv ? Math.sin(t*60)*.03 : 0; toonW(sh, 9.4, karim({mood: u < rv ? 'surpris' : 'colere', arms: u < rv ? {l: -.6, r: -.6} : {l: 'shrug', r: 'shrug'}, bob: u < rv ? .04*Math.sin(t*50) : undefined}), t);
    const m = mouth(0, 9.4); if (k < .5) breath(m[0] + 30, m[1], t, 1.4); snow(t); if (u < rv) thermo(930, 1180, .6, t); },
  // le gardien en doudoune, plié en deux dans les cages
  gardien: (u, t) => { CAM = {x: 0, y: 1.3, z: .6, pit: .02, f: 1500, cy: 1040}; drawScene(t, crowdActors(t).filter(a => a.z > 10)); cold();
    const fl = Math.sin(t*9); toonW(0, 4.6, Object.assign({}, GK, {mood: 'colere', arms: {l: 1.1 + .25*fl, r: 1.1 - .25*fl}, spread: .22, bob: .05*Math.sin(t*40)}), t);
    const m = mouth(0, 4.6); breath(m[0] + 20, m[1], t, 1.2); snow(t); },
  // claquettes chaussettes au city, en plein hiver
  claquettes: (u, t) => { CAM = {x: -1, y: 1.0, z: 5.2, pit: -.02, f: 1400, cy: 1000}; drawScene(t, crowdActors(t).filter(a => a.z > 12)); cold();
    const w = walkTo([-3.2, 9.6], [1.2, 9.6], 0, 1.3, u); toonW(w.x, w.z, Object.assign({}, CLQ, {mood: 'rire', walk: w.walking, look: 1, arms: w.walking ? undefined : {l: 'hip', r: 'up'}}), t);
    const m = mouth(w.x, w.z); breath(m[0] + 20, m[1], t, 1.1); snow(t); },
  // il fait des passes... avec son bonnet
  bonnet: (u, t) => { CAM = {x: 0, y: 1.3, z: 2.6, pit: .02, f: 1350, cy: 1010}; drawScene(t, crowdActors(t).filter(a => a.z > 13)); cold(); const per = .95, ph = (u % per)/per, go = Math.floor(u/per) % 2;
    const kA = go === 0 && ph < .2 ? Math.sin(Math.PI*ph/.2) : 0, kB = go === 1 && ph < .2 ? Math.sin(Math.PI*ph/.2) : 0;
    toonW(-1.35, 9.2, Object.assign({}, BNT, {mood: 'rire', look: 1, kick: kA*.9}), t); toonW(1.35, 9.2, Object.assign({}, BNT2, {mood: 'surpris', look: -1, kick: kB*.9}), t);
    const a = P(-1.0, .3, 9.0), b = P(1.0, .3, 9.0), from = go ? b : a, to = go ? a : b, x = from[0] + (to[0] - from[0])*ph, y = from[1] - Math.sin(Math.PI*ph)*200;
    bonnetObj(x, y, 34, u*9); snow(t); },
  // 30 minutes de tram (tram et rails de profil)
  tram: (u, t) => { const g = X.createLinearGradient(0, 0, 0, 1200); g.addColorStop(0, '#0b1030'); g.addColorStop(1, '#2a1f4d'); X.fillStyle = g; X.fillRect(0, 0, W, H);
    for (let i = 0; i < 9; i++){ const bx = ((i*170 - u*260) % 1530 + 1530) % 1530 - 220; X.fillStyle = '#1e293b'; X.fillRect(bx, 380 + (i % 3)*60, 150, 900); for (let r = 0; r < 8; r++) for (let c = 0; c < 3; c++){ X.fillStyle = (i + r + c) % 3 ? '#fbbf24' : '#334155'; X.fillRect(bx + 18 + c*44, 420 + (i % 3)*60 + r*90, 28, 44); } }
    X.fillStyle = '#374151'; X.fillRect(0, 1360, W, 560); X.fillStyle = '#9ca3af'; X.fillRect(0, 1392, W, 12); X.fillRect(0, 1430, W, 12); for (let x = -((u*400) % 90); x < W; x += 90){ X.fillStyle = '#57534e'; X.fillRect(x, 1404, 50, 26); }
    for (let x = -((u*400) % 360); x < W; x += 360){ X.fillStyle = '#4b5563'; X.fillRect(x, 560, 10, 800); } X.strokeStyle = '#6b7280'; X.lineWidth = 4; X.beginPath(); X.moveTo(0, 580); X.lineTo(W, 580); X.stroke();
    const bob = Math.sin(t*14)*3; X.save(); X.translate(0, bob);
    X.fillStyle = '#e5e7eb'; X.beginPath(); X.roundRect(-80, 760, 1240, 620, 60); X.fill(); X.fillStyle = '#dc2626'; X.fillRect(-80, 1180, 1240, 40); X.fillStyle = '#9ca3af'; X.fillRect(-80, 1320, 1240, 40);
    X.fillStyle = '#1f2937'; X.fillRect(560, 700, 120, 60); X.strokeStyle = '#1f2937'; X.lineWidth = 6; X.beginPath(); X.moveTo(580, 700); X.lineTo(640, 590); X.lineTo(700, 700); X.stroke();
    for (const wx of [-20, 300]){ X.fillStyle = '#0f172a'; X.beginPath(); X.roundRect(wx, 820, 280, 300, 24); X.fill(); } X.fillStyle = '#0f172a'; X.beginPath(); X.roundRect(640, 820, 420, 300, 24); X.fill();
    X.save(); X.beginPath(); X.roundRect(640, 820, 420, 300, 24); X.clip(); X.fillStyle = '#fef3c7'; X.globalAlpha = .18; X.fillRect(640, 820, 420, 300); X.globalAlpha = 1;
    toon(850, 870, 58, karim({mood: u < 1 ? 'triste' : 'colere', look: -1, arms: {l: 'down', r: 'phone'}, noLegs: true, bob: 0}), t); X.restore();
    X.fillStyle = 'rgba(186,230,253,.25)'; X.fillRect(640, 820, 420, 300); X.strokeStyle = '#94a3b8'; X.lineWidth = 8; X.strokeRect(640, 820, 420, 300);
    for (const wx of [60, 980]){ X.fillStyle = '#111'; X.beginPath(); X.arc(wx, 1380, 62, 0, 7); X.fill(); X.fillStyle = '#6b7280'; X.beginPath(); X.arc(wx, 1380, 26, 0, 7); X.fill(); }
    X.fillStyle = '#16a34a'; X.beginPath(); X.roundRect(330, 1240, 420, 60, 30); X.fill(); X.fillStyle = '#fff'; X.font = '800 34px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('T2 · TERMINUS', 540, 1271); X.restore(); snow(t, .6); },
  // zéro ballon touché : Karim sur le côté, au milieu de la foule
  zero: (u, t) => { CAM = {x: 7.6, y: 1.45, z: 6.2, pit: .03, f: 1350, cy: 1020}; drawScene(t, crowdActors(t).filter(a => a.z > 11).concat(queueActors(4).map(q => Object.assign(q, {z: q.z + 3})))); cold();
    toonW(8.0, 9.6, karim({mood: u < .8 ? 'triste' : 'colere', look: -1, arms: {l: 'hip', r: 'hip'}}), t); const m = mouth(8.0, 9.6); breath(m[0] - 20, m[1], t, 1.2, -1); snow(t); },
  // tout Lyon est là : vue d'en haut, city blindé + file d'attente
  foule: (u, t) => { CAM = {x: -2 + u*.6, y: 8.5, z: -4, pit: .28, f: 1150, cy: 1050}; drawScene(t, crowdActors(t).concat(queueActors(7)), () => {}); cold(.12); snow(t, .8); },
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H); holdHand(SK.clair, '#f0812f'); phoneKey(); },
  // le city vide trouvé sur FootZone : Karim enfin seul avec le ballon, même s'il gèle
  fin: (u, t) => { CAM = {x: 0, y: 1.7, z: 6.0 + u*.2, pit: .04, f: 1250, cy: 1060}; drawScene(t, [{id: 7, x: -5, z: 20, mode: 'run', look: 1, mood: 'laugh'}, {id: 9, x: 4.5, z: 22, mode: 'idle', mood: 'smile'}]); cold(.1);
    const ph = (t/.7) % 1, kick = ph < .2 ? Math.sin(Math.PI*ph/.2) : 0; toonW(0, 11, karim({mood: 'rire', kick: kick*.5}), t);
    const fp = P(.3, .4 + 1.0*Math.sin(Math.PI*ph), 10.6); soccer(fp[0], fp[1], 44, t*6); const m = mouth(0, 11); breath(m[0] + 20, m[1], t, 1); snow(t, .7); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : thermomètre à 1°C + city vide sous la neige
const DATA_END = { card: (t) => {
  CAM = {x: 0, y: 6.5, z: -2, pit: .24, f: 1150, cy: 1050}; drawScene(t + 40, []); cold(.18); snow(t + 40); const e = ease(cl(t/.4, 0, 1)); X.fillStyle = `rgba(6,10,34,${.6*e})`; X.fillRect(0, 0, W, H);
  const s = ease(cl((t - .1)/.35, 0, 1)); X.save(); X.globalAlpha = s; thermo(380, 380 + (1 - s)*80, .85, t); X.restore();
  aText('MÊME À 1°C 🥶', 540, 600, 84, '#ffffff', cl((t - .45)/.3, 0, 1)); aText('Y\'A UN CITY LIBRE PRÈS DE TOI', 540, 700, 62, '#facc15', cl((t - .6)/.3, 0, 1));
  const k = ease(cl((t - .8)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 85*k, 930 - 180*k, 170*k, 180*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1)/.35, 0, 1); const lw = 700, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 960, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1160, '#16a34a', '#fff', cl((t - 1.2)/.3, 0, 1)); p('LIEN EN COMMENTAIRE ÉPINGLÉ ↓', 1265, '#facc15', '#111', cl((t - 1.35)/.3, 0, 1));
  badgeAt('🏟️ BLINDÉ 7 BIENTÔT 👀', 1700, cl((t - 1.6)/.3, 0, 1)); } };
