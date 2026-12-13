// Spécial OL-OM : le groupe de potes en guerre civile avant le match (sans logos, juste les couleurs)
const CROWD = Array.from({length: 26}, (_, i) => { const r = rnd(2200 + i*5); return {id: i + 1, x: -7.5 + r()*15, z: 10 + r()*16, ph: r()*6.28}; });
const OL = {top: '#f8fafc', num: '3', shorts: '#1e3a8a', socks: '#1e3a8a'}, OM = {top: '#7dd3fc', num: '7', shorts: '#f8fafc', socks: '#f8fafc'};
function fans(t){ return CROWD.map(c => ({id: c.id, x: c.x + Math.sin(t*1.2 + c.ph)*.3, z: c.z, mode: 'idle', look: c.x < 0 ? 1 : -1, mood: ['angry', 'laugh', 'talk', 'surprised'][c.id % 4]})); }
const KW = {topType: 'sweat', pants: '#1f2937'};
function karim(o){ return who('karim', Object.assign({}, KW, o)); }
// panneau d'affichage du match
function board(x, y, s, a, b, sub){ X.save(); X.translate(x, y); X.scale(s, s); X.fillStyle = 'rgba(0,0,0,.35)'; X.beginPath(); X.roundRect(-330, -110, 660, 250, 34); X.fill();
  rr(-320, -120, 640, 240, 30, '#0f172a'); X.lineWidth = 6; X.strokeStyle = '#22c55e'; X.beginPath(); X.roundRect(-320, -120, 640, 240, 30); X.stroke();
  rr(-290, -90, 220, 130, 20, '#f8fafc'); rr(70, -90, 220, 130, 20, '#7dd3fc');
  X.font = '400 100px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillStyle = '#1e3a8a'; X.fillText(a, -180, -22); X.fillStyle = '#0c4a6e'; X.fillText(b, 180, -22);
  X.fillStyle = '#facc15'; X.font = '400 80px Anton'; X.fillText('VS', 0, -22); X.fillStyle = '#ffffff'; X.font = '800 44px Inter'; X.fillText(sub, 0, 82); X.restore(); }
// le groupe de potes dans un vrai téléphone : les messages tombent et ça s'énerve
const MSGS = [[.15, 'Yanis', '3-0 pour Lyon ce soir 🔴🔵', 0], [.55, 'Rayan', 'Marseille va vous manger 😂', 1], [.95, 'Yanis', 't\'es fou toi 🤬', 0], [1.3, 'Rayan', 'on en reparle à 22h45 😭', 1], [1.7, 'Sofiane', 'c\'est à quelle heure le match ??', 0], [2.2, 'Yanis', 'QUITTE LE GROUPE 💀', 0]];
function groupChat(u, t, x, y, s){ X.save(); X.translate(x, y); X.scale(s, s);
  rr(-290, -560, 580, 1120, 70, '#0b0f19'); X.lineWidth = 6; X.strokeStyle = '#475569'; X.beginPath(); X.roundRect(-290, -560, 580, 1120, 70); X.stroke();
  rr(-262, -532, 524, 1064, 52, '#111827'); rr(-262, -532, 524, 130, 0, '#1f2937'); rr(-60, -522, 120, 26, 13, '#0b0f19');
  X.fillStyle = '#fff'; X.font = '800 30px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('Les potes du city ⚽', 0, -450); X.fillStyle = '#94a3b8'; X.font = '500 22px Inter'; X.fillText('6 membres · en ligne', 0, -418);
  let yy = -360; for (const [t0, n, m, side] of MSGS){ if (u < t0) break; const k = ease(cl((u - t0)/.18, 0, 1)); X.font = '600 26px Inter'; const w = Math.min(420, X.measureText(m).width + 44), bx = side ? 240 - w : -240;
    X.save(); X.globalAlpha = k; X.translate(0, (1 - k)*30); rr(bx, yy, w, 96, 26, side ? '#16a34a' : '#334155'); X.fillStyle = side ? '#dcfce7' : '#facc15'; X.font = '800 20px Inter'; X.textAlign = 'left'; X.fillText(n, bx + 22, yy + 26);
    X.fillStyle = '#fff'; X.font = '600 26px Inter'; X.fillText(m, bx + 22, yy + 64); X.restore(); yy += 118; }
  X.restore(); }
function bubble(x, y, txt, col = '#ffffff', fg = '#111827'){ X.save(); X.font = '400 64px Anton'; const w = X.measureText(txt).width + 70; rr(x - w/2, y - 60, w, 110, 40, col); X.beginPath(); X.moveTo(x - 20, y + 48); X.lineTo(x, y + 90); X.lineTo(x + 22, y + 48); X.fillStyle = col; X.fill();
  X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(txt, x, y - 2); X.restore(); }
const SCENES = {
  // accroche : panneau OL – OM 20H45 au-dessus du city, les supporters des deux côtés
  hook: (u, t) => { CAM = {x: 0, y: 2.6, z: 2, pit: .08, f: 1300, cy: 1080}; drawScene(t, fans(t)); const k = ease(cl((u - .1)/.4, 0, 1)); board(540, 760, .6 + .4*k, 'OL', 'OM', 'CE SOIR · 20H45'); },
  // le groupe de potes en guerre civile
  groupe: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.55)'; X.fillRect(0, 0, W, H);
    const sh = u > 2.05 ? Math.sin(t*70)*8 : 0; groupChat(u, t, 540 + sh, 1010, 1); },
  // celui qui dit 3-0 pour Lyon
  p1: (u, t) => { CAM = {x: 0, y: 1.5, z: 5.2, pit: .03, f: 1450, cy: 1040}; drawScene(t, fans(t).filter(f => f.z > 15));
    toonW(0, 9, who('yanis', Object.assign({}, OL, {topType: 'maillot', hair: 'degrade', mood: 'rire', arms: {l: 'up', r: 'up'}})), t); bubble(540, 470, '3-0 🔴🔵'); },
  // celui qui jure que Marseille va les manger
  p2: (u, t) => { CAM = {x: 0, y: 1.5, z: 5.2, pit: .03, f: 1450, cy: 1040}; drawScene(t, fans(t).filter(f => f.z > 15));
    toonW(0, 9, who('rayan', Object.assign({}, OM, {topType: 'maillot', mood: u > 1.5 ? 'rire' : 'colere', arms: {l: 'hip', r: 'point'}})), t); bubble(540, 470, 'ILS VONT SE FAIRE MANGER 😂', '#7dd3fc'); },
  // et celui qui sait même pas à quelle heure c'est
  p3: (u, t) => { CAM = {x: 0, y: 1.5, z: 5.2, pit: .03, f: 1450, cy: 1040}; drawScene(t, fans(t).filter(f => f.z > 15));
    toonW(0, 9, who('sofiane', {topType: 'sweat', top: '#a16207', pants: '#374151', mood: 'surpris', arms: {l: 'shrug', r: 'shrug'}}), t); bubble(540, 470, 'C\'EST À QUELLE HEURE ? 🤔', '#facc15'); },
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H); holdHand(SK.clair, '#f0812f'); phoneKey(); },
  // demain au city : Lyon contre Marseille pour départager tout le monde
  city: (u, t) => { CAM = {x: Math.sin(u*.5)*.8, y: 1.8, z: 5.5, pit: .05, f: 1400, cy: 1050}; drawScene(t, []);
    const ph = (t/1.4) % 1, bx = -2 + 4*Math.abs(ph*2 - 1); /* ballon */
    toonW(-1.9, 9.6, who('yanis', Object.assign({}, OL, {topType: 'maillot', hair: 'degrade', mood: 'colere', walk: true, look: 1})), t);
    toonW(1.9, 10, who('rayan', Object.assign({}, OM, {topType: 'maillot', mood: 'rire', walk: true, look: -1})), t);
    toonW(-.7, 12, who('ilyes', Object.assign({}, OL, {topType: 'maillot', num: '10', mood: 'content', walk: true, look: 1})), t);
    toonW(.9, 12.6, who('lina', Object.assign({}, OM, {topType: 'maillot', num: '9', mood: 'surpris', walk: true, look: -1})), t);
    const p = P(bx, .3 + .8*Math.abs(Math.sin(Math.PI*ph*2)), 11); if (p) soccer(p[0], p[1], 32, t*7); },
  // alors, ton prono ?
  fin: (u, t) => { CAM = {x: 0, y: 1.6, z: 5.5, pit: .03, f: 1450, cy: 1040}; drawScene(t, fans(t).filter(f => f.z > 16));
    toonW(0, 8.8, karim({mood: 'rire', arms: {l: 'hip', r: 'point'}}), t); bubble(540, 480, 'TON PRONO ? 👇', '#22c55e', '#06150c'); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : le panneau OL ? – ? OM, prono en commentaire
const DATA_END = { card: (t) => {
  CAM = {x: 0, y: 6.5, z: -2, pit: .24, f: 1150, cy: 1050}; drawScene(t + 40, fans(t + 40)); const e = ease(cl(t/.4, 0, 1)); X.fillStyle = `rgba(6,10,34,${.62*e})`; X.fillRect(0, 0, W, H);
  const s = ease(cl((t - .1)/.35, 0, 1)); X.save(); X.globalAlpha = s; board(540, 420, .95, 'OL ?', '? OM', '20H45 · TON PRONO ?'); X.restore();
  aText('ÉCRIS TON SCORE EN COMMENTAIRE 👇', 540, 650, 64, '#ffffff', cl((t - .45)/.3, 0, 1)); aText('ON VERRA QUI AVAIT RAISON 😤', 540, 745, 58, '#facc15', cl((t - .6)/.3, 0, 1));
  const k = ease(cl((t - .8)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 85*k, 960 - 180*k, 170*k, 180*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1)/.35, 0, 1); const lw = 700, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 990, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1190, '#16a34a', '#fff', cl((t - 1.2)/.3, 0, 1)); p('LIEN EN COMMENTAIRE ÉPINGLÉ ↓', 1295, '#facc15', '#111', cl((t - 1.35)/.3, 0, 1));
  badgeAt('⚽ ET DEMAIN, ON RÈGLE ÇA AU CITY', 1700, cl((t - 1.6)/.3, 0, 1)); } };
