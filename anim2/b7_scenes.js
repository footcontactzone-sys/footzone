// Les galères du city ép. 15 : « 13 balles » — le foot en salle à 12,99 € vs le city gratuit d'à côté
const CROWD = Array.from({length: 10}, (_, i) => { const r = rnd(700 + i*13); return {id: i + 1, x: -7 + r()*14, z: 14 + r()*13, ph: r()*6.28, sp: .5 + r()*.8, ax: 1.5 + r()*2.5, az: .6 + r()*1.5}; });
function crowdActors(t){ return CROWD.map(c => ({id: c.id, x: cl(c.x + Math.sin(t*c.sp + c.ph)*c.ax, -8.3, 8.3), z: cl(c.z + Math.cos(t*c.sp*.8 + c.ph)*c.az, 4, 28.5), mode: 'run', look: Math.sign(Math.cos(t*c.sp + c.ph)) || 1, mood: ['laugh', 'talk', 'smile', 'surprised'][c.id % 4]})); }
const KW = {topType: 'sweat', pants: '#1f2937'};
function karim(o){ return who('karim', Object.assign({}, KW, o)); }
// le pote qui paye la salle : survêt de marque, casquette, fier de lui
const POTE = {skin: '#7a4a2c', hair: 'casquette', cap: '#f8fafc', hc: '#111', beard: 'bouc', topType: 'sweat', top: '#1d4ed8', pants: '#111827', seed: 11};
// ticket de caisse « 12,99 € »
function ticket(x, y, s, rot, txt = '12,99 €'){ X.save(); X.translate(x, y); X.rotate(rot); X.scale(s, s);
  X.fillStyle = 'rgba(0,0,0,.3)'; X.fillRect(-118, -148, 244, 308); X.fillStyle = '#fefce8'; X.beginPath(); X.moveTo(-122, -152);
  for (let i = 0; i <= 10; i++) X.lineTo(-122 + i*24.4, -152 + (i % 2 ? 10 : 0)); X.lineTo(122, 150); for (let i = 10; i >= 0; i--) X.lineTo(-122 + i*24.4, 150 - (i % 2 ? 10 : 0)); X.closePath(); X.fill();
  X.fillStyle = '#334155'; X.font = '800 22px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('FOOT EN SALLE', 0, -112); X.fillText('1 PERSONNE · 1 H', 0, -78);
  X.strokeStyle = '#94a3b8'; X.setLineDash([8, 6]); X.lineWidth = 3; X.beginPath(); X.moveTo(-100, -52); X.lineTo(100, -52); X.stroke(); X.setLineDash([]);
  X.fillStyle = '#dc2626'; X.font = '400 86px Anton'; X.fillText(txt, 0, 10); X.fillStyle = '#334155'; X.font = '800 22px Inter'; X.fillText('+ LOCATION CHASUBLE 2 €', 0, 78); X.fillText('MERCI ET À BIENTÔT', 0, 112); X.restore(); }
// décor intérieur : salle de foot indoor (mur sombre, néon, comptoir, terminal CB)
function salleDecor(t, neonOn = 1){ const g = X.createLinearGradient(0, 0, 0, 1300); g.addColorStop(0, '#111827'); g.addColorStop(1, '#1f2937'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  // baie vitrée sur le terrain synthétique derrière
  X.fillStyle = '#0b3d2a'; X.fillRect(60, 340, 960, 520); X.fillStyle = '#15803d'; X.fillRect(60, 620, 960, 240); X.strokeStyle = 'rgba(255,255,255,.7)'; X.lineWidth = 5; X.beginPath(); X.moveTo(540, 620); X.lineTo(540, 860); X.stroke(); X.beginPath(); X.ellipse(540, 740, 120, 50, 0, 0, 7); X.stroke();
  for (let i = 0; i < 5; i++){ X.fillStyle = 'rgba(255,255,255,.9)'; X.beginPath(); X.arc(180 + i*180, 370, 16, 0, 7); X.fill(); }
  X.strokeStyle = '#475569'; X.lineWidth = 14; X.strokeRect(60, 340, 960, 520); for (let x = 300; x < 1000; x += 240){ X.lineWidth = 8; X.beginPath(); X.moveTo(x, 340); X.lineTo(x, 860); X.stroke(); }
  X.fillStyle = 'rgba(186,230,253,.08)'; X.fillRect(60, 340, 960, 520);
  // néon
  const fl = neonOn*(.85 + .15*Math.sin(t*23)*Math.sin(t*7)); X.save(); X.shadowColor = '#f472b6'; X.shadowBlur = 40*fl; X.fillStyle = `rgba(244,114,182,${fl})`; X.font = '400 96px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('FOOT EN SALLE', 540, 250); X.restore();
  // sol + comptoir
  X.fillStyle = '#374151'; X.fillRect(0, 1300, W, 620); X.fillStyle = '#4b5563'; for (let x = 0; x < W; x += 120) X.fillRect(x, 1300, 4, 620);
  rr(600, 1050, 520, 330, 20, '#78350f'); rr(580, 1030, 560, 40, 12, '#a16207'); }
function terminal(x, y, s, txt, col = '#22c55e'){ X.save(); X.translate(x, y); X.scale(s, s); rr(-70, -120, 140, 240, 22, '#111827'); rr(-56, -104, 112, 70, 10, '#0f172a');
  X.fillStyle = col; X.font = '800 28px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(txt, 0, -69);
  for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) rr(-48 + c*34, -18 + r*32, 26, 24, 6, '#475569'); X.restore(); }
// tampon « GRATUIT »
function stamp(x, y, k, s = 'GRATUIT'){ if (k <= 0) return; const sc = 1 + 1.6*(1 - ease(k)); X.save(); X.translate(x, y); X.rotate(-.18); X.scale(sc, sc); X.globalAlpha = Math.min(1, k*2);
  X.strokeStyle = '#22c55e'; X.lineWidth = 14; X.beginPath(); X.roundRect(-300, -90, 600, 180, 26); X.stroke(); X.fillStyle = 'rgba(34,197,94,.18)'; X.fill();
  X.fillStyle = '#22c55e'; X.font = '400 150px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 0, 8); X.restore(); }
function coins(t, x, y, n = 8){ for (let i = 0; i < n; i++){ const r = rnd(50 + i), ph = (t*1.2 + r()) % 1; const cx = x + (r() - .5)*500, cy = y + ph*700; X.save(); X.globalAlpha = 1 - ph; X.translate(cx, cy); X.scale(Math.cos(t*6 + i), 1); el(0, 0, 34, 34, '#facc15'); el(0, 0, 24, 24, '#eab308'); X.restore(); } }
const SCENES = {
  // accroche : Karim choqué en gros plan devant le ticket de 12,99 €
  hook: (u, t) => { CAM = {x: 0, y: 1.5, z: 6.4, pit: .03, f: 1500, cy: 1020}; drawScene(t, crowdActors(t).filter(a => a.z > 14));
    toonW(0, 9.4, karim({mood: u < 2.2 ? 'surpris' : 'colere', arms: u < 2.2 ? {l: 'shrug', r: 'shrug'} : {l: 'hip', r: 'point'}}), t);
    const k = ease(cl((u - .5)/.4, 0, 1)); ticket(850, 1560 + (1 - k)*700, .8, .14 + .04*Math.sin(t*3), '13 €'); },
  // le pote fier à l'accueil de la salle, il paye au terminal... « zarma c'est donné »
  salle: (u, t) => { salleDecor(t); const pay = u > 1.6, dn = u > 4.15;
    toon(330, 1700 - 8.75*92, 92, Object.assign({}, POTE, {mood: dn ? 'rire' : 'content', look: 1, arms: dn ? {l: 'hip', r: 'up'} : {l: 'down', r: pay ? 'point' : 'down'}}), t);
    terminal(860, 960, 1.1, pay ? '12,99 €' : 'BONJOUR', pay ? '#facc15' : '#22c55e');
    if (u > 2.0){ const k = ease(cl((u - 2.0)/.35, 0, 1)); ticket(760, 560 + (1 - k)*300, .95*k, -.12 + .05*Math.sin(t*4)); }
    if (dn) coins(t, 540, 300, 10); },
  // pendant ce temps : le city d'à côté, vide... GRATUIT
  city: (u, t) => { CAM = {x: -1.2 + u*.3, y: 2.4, z: 2.5, pit: .09, f: 1300, cy: 1050};
    const w = walkTo([-6, 8], [-.5, 10], .3, 2.2, u); drawScene(t, crowdActors(t).filter((a, i) => i < 3 && a.z > 20));
    const ph = (t/.7) % 1, kk = !w.walking && u > 2.5 && ph < .2 ? Math.sin(Math.PI*ph/.2) : 0;
    toonW(w.x, w.z, karim({mood: u > 2.3 ? 'rire' : 'content', walk: w.walking, look: 1, kick: kk*.5}), t);
    const fp = P(w.x + .35, .4 + (w.walking ? .05 : .9*Math.sin(Math.PI*ph)), w.z - .3); if (fp) soccer(fp[0], fp[1], 30, t*6);
    stamp(540, 520, cl((u - 2.38)/.35, 0, 1)); },
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H); holdHand(SK.clair, '#f0812f'); phoneKey(); },
  // un clic sur le lien et les potes débarquent au city
  lien: (u, t) => { CAM = {x: 0, y: 1.6, z: 3.2, pit: .03, f: 1350, cy: 1040}; const a1 = walkTo([-7, 13], [-2.2, 11.5], .8, 1.6, u), a2 = walkTo([7, 14], [2.4, 12], 1.4, 1.6, u);
    drawScene(t, crowdActors(t).filter(a => a.z > 18));
    toonW(a1.x, a1.z, who('ilyes', {mood: 'rire', walk: a1.walking, look: 1, arms: a1.walking ? undefined : {l: 'up', r: 'down'}}), t);
    toonW(a2.x, a2.z, who('rayan', {mood: 'content', walk: a2.walking, look: -1}), t);
    toonW(0, 8.6, karim({mood: u > 1.5 ? 'rire' : 'content', arms: u < 1.5 ? {l: 'down', r: 'phone'} : {l: 'up', r: 'up'}}), t); },
  // et l'autre miskine qui repaye 12,99 € à la salle
  fin: (u, t) => { salleDecor(t, .7); toon(330, 1700 - 8.75*92, 92, Object.assign({}, POTE, {mood: 'triste', look: 1, arms: {l: 'down', r: 'point'}, bob: .02*Math.sin(t*3)}), t);
    terminal(860, 960, 1.1, 'ENCORE ?', '#ef4444'); ticket(760, 600, .85, .1, '12,99 €'); X.fillStyle = 'rgba(0,0,30,.25)'; X.fillRect(0, 0, W, H); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : la tirelire qui reste pleine
function tirelire(x, y, s, t){ X.save(); X.translate(x, y); X.scale(s, s); X.rotate(.05*Math.sin(t*3));
  el(0, 0, 210, 160, '#f9a8d4'); el(190, -10, 60, 55, '#f472b6'); el(205, -25, 10, 12, '#9d174d'); el(205, 5, 10, 12, '#9d174d'); el(-110, -140, 40, 50, '#f472b6');
  rr(-120, 120, 50, 80, 18, '#f472b6'); rr(70, 120, 50, 80, 18, '#f472b6'); rr(-60, -165, 120, 18, 9, '#831843'); el(90, -50, 14, 14, '#111');
  X.strokeStyle = '#f472b6'; X.lineWidth = 12; X.beginPath(); X.arc(-230, -10, 30, 1, 5); X.stroke(); X.restore(); }
const DATA_END = { card: (t) => {
  CAM = {x: 0, y: 6.5, z: -2, pit: .24, f: 1150, cy: 1050}; drawScene(t + 40, []); const e = ease(cl(t/.4, 0, 1)); X.fillStyle = `rgba(6,10,34,${.62*e})`; X.fillRect(0, 0, W, H);
  const s = ease(cl((t - .1)/.35, 0, 1)); tirelire(540, 400 + (1 - s)*120, .8*s, t); coins(t, 540, 60, 6);
  aText('0 € POUR JOUER 💸', 540, 650, 92, '#ffffff', cl((t - .45)/.3, 0, 1)); aText('LE CITY EST GRATUIT, FRÈRE', 540, 755, 62, '#facc15', cl((t - .6)/.3, 0, 1));
  const k = ease(cl((t - .8)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 85*k, 960 - 180*k, 170*k, 180*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1)/.35, 0, 1); const lw = 700, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 990, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1190, '#16a34a', '#fff', cl((t - 1.2)/.3, 0, 1)); p('LIEN EN COMMENTAIRE ÉPINGLÉ ↓', 1295, '#facc15', '#111', cl((t - 1.35)/.3, 0, 1));
  badgeAt('🎬 ÉP. 16 BIENTÔT 👀', 1700, cl((t - 1.6)/.3, 0, 1)); } };
