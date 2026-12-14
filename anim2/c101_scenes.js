// Fête des 100 joueurs
const CROWD = Array.from({length: 22}, (_, i) => { const r = rnd(1300 + i*7); return {id: i + 1, x: -7 + r()*14, z: 9 + r()*16, ph: r()*6.28}; });
function party(t, dz = 0){ return CROWD.map(c => ({id: c.id, x: c.x + Math.sin(t*1.3 + c.ph)*.4, z: c.z + dz, mode: 'idle', look: Math.sin(t + c.ph) > 0 ? 1 : -1, mood: ['laugh', 'talk', 'smile', 'surprised'][c.id % 4], dance: true})); }
const KW = {topType: 'sweat', pants: '#1f2937'};
function karim(o){ return who('karim', Object.assign({}, KW, o)); }
// confettis
const CONF = Array.from({length: 160}, (_, i) => { const r = rnd(4000 + i); return {x: r()*1080, y: r()*1920, v: 160 + r()*260, w: r()*6.28, c: ['#22c55e', '#facc15', '#f472b6', '#38bdf8', '#ffffff', '#f97316'][i % 6], s: 10 + r()*12}; });
function confetti(t, a = 1){ X.save(); X.globalAlpha = a; for (const f of CONF){ const y = (f.y + t*f.v) % 2000 - 40, x = (f.x + Math.sin(t*2 + f.w)*40 + 1080) % 1080;
  X.save(); X.translate(x, y); X.rotate(t*4 + f.w); X.scale(1, Math.cos(t*6 + f.w)); X.fillStyle = f.c; X.fillRect(-f.s/2, -f.s/4, f.s, f.s/2); X.restore(); } X.restore(); }
// gros compteur qui monte
function counter(n, x, y, s, col = '#ffffff'){ X.save(); X.translate(x, y); X.scale(s, s); X.font = '400 300px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle';
  X.lineWidth = 18; X.strokeStyle = 'rgba(0,0,0,.35)'; const ss = n >= 100 ? n + "+" : String(n); X.strokeText(ss, 0, 0); X.fillStyle = col; X.fillText(ss, 0, 0); X.restore(); }
function silhouette(x, y, s, t){ X.save(); X.translate(x, y); X.scale(s, s); X.globalAlpha = .55 + .2*Math.sin(t*5); X.setLineDash([16, 12]); X.lineWidth = 8; X.strokeStyle = '#facc15';
  X.beginPath(); X.arc(0, -330, 70, 0, 7); X.stroke(); X.beginPath(); X.roundRect(-110, -250, 220, 300, 60); X.stroke(); X.beginPath(); X.moveTo(-60, 50); X.lineTo(-60, 260); X.moveTo(60, 50); X.lineTo(60, 260); X.stroke(); X.setLineDash([]);
  X.globalAlpha = 1; X.fillStyle = '#facc15'; X.font = '400 150px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('?', 0, -120); X.restore(); }
const SCENES = {
  // accroche : le compteur file jusqu'à 99 au-dessus du city, la foule fait la fête
  hook: (u, t) => { CAM = {x: 0, y: 3.2, z: 1, pit: .1, f: 1250, cy: 1100}; drawScene(t, party(t));
    const n = Math.min(100, Math.floor(100*ease(cl((u - .2)/2.0, 0, 1)))); counter(n, 540, 760, 1, n === 100 ? '#22c55e' : '#ffffff'); },
  // CENT, wallah : le 100 explose en grand, confettis partout
  cent: (u, t) => { CAM = {x: 0, y: 3.2, z: 1, pit: .1, f: 1250, cy: 1100}; drawScene(t, party(t)); const k = ease(cl(u/.25, 0, 1)); counter(100, 540, 760, .8 + .5*k + .04*Math.sin(t*9), '#22c55e'); confetti(t); },
  // il en manque un… la place vide au milieu de l'équipe, c'est toi
  manque: (u, t) => { CAM = {x: 0, y: 1.5, z: 4.2, pit: .03, f: 1400, cy: 1030}; drawScene(t, []);
    const L = [['ilyes', -2.7], ['rayan', -1.35], ['lina', 1.35], ['sofiane', 2.7]]; for (const [n, x] of L) toonW(x, 10, who(n, {mood: 'content', arms: {l: 'down', r: 'down'}, look: x < 0 ? 1 : -1}), t);
    const p = P(0, 0, 10); if (p){ const sc = p[2]/235; silhouette(p[0], p[1] - 150*sc, sc, t); }
    if (u > .2){ const k = ease(cl((u - .2)/.3, 0, 1)); X.save(); X.globalAlpha = k; X.translate(540, 560); X.scale(.6 + .4*k, .6 + .4*k); X.font = '400 120px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillStyle = '#facc15'; X.fillText('🫵 ET TOI ?', 0, 0); X.restore(); } },
  // merci : tout le monde danse au city, confettis
  merci: (u, t) => { CAM = {x: Math.sin(u*.6)*1.2, y: 2.2, z: 3.5, pit: .06, f: 1300, cy: 1060}; drawScene(t, party(t, -2));
    toonW(0, 8.2, karim({mood: 'rire', arms: {l: 'up', r: 'up'}, dance: true}), t); confetti(t, .85); },
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H); holdHand(SK.clair, '#f0812f'); phoneKey(); },
  // le centième, on t'attend : Karim te montre du doigt, ballon au pied
  fin: (u, t) => { CAM = {x: 0, y: 1.6, z: 5.5, pit: .03, f: 1450, cy: 1040}; drawScene(t, party(t, 3).slice(0, 8));
    toonW(0, 8.8, karim({mood: 'rire', arms: {l: 'hip', r: 'point'}}), t); const p = P(.5, .25, 8.5); if (p) soccer(p[0], p[1], 34, 0); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : 100 ✅, prochain objectif 1 000
const DATA_END = { card: (t) => {
  CAM = {x: 0, y: 6.5, z: -2, pit: .24, f: 1150, cy: 1050}; drawScene(t + 40, []); const e = ease(cl(t/.4, 0, 1)); X.fillStyle = `rgba(6,10,34,${.62*e})`; X.fillRect(0, 0, W, H); confetti(t + 3, .7);
  const s = ease(cl((t - .1)/.35, 0, 1)); X.save(); X.globalAlpha = s; counter(100, 470, 400, .85, '#22c55e'); X.font = '400 150px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillStyle = '#ffffff'; X.fillText('✅', 760, 400); X.restore();
  aText('PROCHAIN OBJECTIF : 1 000 🎯', 540, 640, 74, '#ffffff', cl((t - .45)/.3, 0, 1)); aText('MERCI À VOUS, +100 JOUEURS 💚', 540, 745, 58, '#facc15', cl((t - .6)/.3, 0, 1));
  const k = ease(cl((t - .8)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 85*k, 960 - 180*k, 170*k, 180*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1)/.35, 0, 1); const lw = 700, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 990, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1190, '#16a34a', '#fff', cl((t - 1.2)/.3, 0, 1)); p('LIEN EN COMMENTAIRE ÉPINGLÉ ↓', 1295, '#facc15', '#111', cl((t - 1.35)/.3, 0, 1));
  badgeAt('💬 PRÉSENTE-TOI DANS ZONEDÉBAT', 1700, cl((t - 1.6)/.3, 0, 1)); } };
