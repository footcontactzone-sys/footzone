// Le JT du city · flash spécial : la carte joueur façon FUT + les ligues de pronos entre potes
const CROWD = Array.from({length: 12}, (_, i) => { const r = rnd(900 + i*17); return {id: i + 1, x: -7 + r()*14, z: 14 + r()*13, ph: r()*6.28}; });
function rieurs(t){ return CROWD.map(c => ({id: c.id, x: c.x + Math.sin(t*1.1 + c.ph)*.3, z: c.z, mode: 'idle', look: c.x < 0 ? 1 : -1, mood: ['laugh', 'laugh', 'talk', 'surprised'][c.id % 4]})); }
const R7 = {topType: 'maillot', top: '#1d4ed8', num: '7', shorts: '#f8fafc', socks: '#1d4ed8'};
function rayan(o){ return who('rayan', Object.assign({}, R7, o)); }
function studioBg(t){ CAM = {x: 0, y: 1.15, z: 16.0, pit: .0, f: 1300, cy: 980}; drawScene(t, []); X.fillStyle = 'rgba(15,10,45,.35)'; X.fillRect(0, 0, W, H); }
function live(t){ X.save(); X.fillStyle = 'rgba(239,68,68,.95)'; X.beginPath(); X.roundRect(60, 1505, 230, 58, 12); X.fill(); X.fillStyle = '#fff'; X.font = '900 32px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText((Math.floor(t*2) % 2 ? '● ' : '○ ') + 'EN DIRECT', 175, 1535); X.restore(); }
function flash(t, k){ X.save(); X.globalAlpha = k; X.translate(0, (1 - k)*-60); X.fillStyle = '#facc15'; X.fillRect(0, 300, W, 120); X.fillStyle = '#111827'; X.font = '400 88px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle';
  X.fillText('⚡ FLASH SPÉCIAL ⚡', 540 + Math.sin(t*20)*2, 362); X.restore(); }
// la carte joueur (image générée par l'appli), recadrée sur la carte
function carte(img, x, y, s, rot = 0, sx = 1, glow = 0){ if (!img) return; X.save(); X.translate(x, y); X.rotate(rot); X.scale(s*sx, s);
  if (glow){ X.shadowColor = 'rgba(250,204,21,.8)'; X.shadowBlur = 80*glow; } X.drawImage(img, 170, 50, 740, 1090, -370, -545, 740, 1090); X.restore(); }
function sparkles(t, x, y, n = 14){ for (let i = 0; i < n; i++){ const r = rnd(80 + i), a = r()*6.28 + t*.6, d = 260 + 120*Math.sin(t*2 + i); X.save(); X.globalAlpha = .5 + .5*Math.sin(t*5 + i);
  X.fillStyle = '#facc15'; X.translate(x + Math.cos(a)*d, y + Math.sin(a)*d*1.3); X.rotate(t + i); X.fillRect(-6, -6, 12, 12); X.restore(); } }
// le sandwich grec (en vrai, à l'écran)
function grec(x, y, s, t){ X.save(); X.translate(x, y); X.scale(s, s); X.rotate(-.15 + .05*Math.sin(t*3));
  X.fillStyle = '#f5d9a0'; X.beginPath(); X.moveTo(-200, -40); X.quadraticCurveTo(0, -230, 200, -40); X.lineTo(170, 160); X.lineTo(-170, 160); X.closePath(); X.fill();
  X.fillStyle = '#8b4513'; for (let i = 0; i < 9; i++){ X.beginPath(); X.ellipse(-130 + i*32, -55 + Math.sin(i)*12, 30, 18, i, 0, 7); X.fill(); }
  X.fillStyle = '#16a34a'; for (let i = 0; i < 7; i++){ X.beginPath(); X.ellipse(-110 + i*36, -95, 22, 10, -.4 + i*.2, 0, 7); X.fill(); }
  X.fillStyle = '#ef4444'; for (let i = 0; i < 5; i++){ X.beginPath(); X.arc(-90 + i*45, -75, 14, 0, 7); X.fill(); }
  X.fillStyle = '#fef3c7'; X.beginPath(); X.ellipse(0, -110, 150, 30, 0, 0, 7); X.fill();
  rr(-190, 40, 380, 150, 18, '#e5e7eb'); X.fillStyle = '#1d4ed8'; X.font = '400 64px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('GREC 🥙 8 €', 0, 118); X.restore(); }
const SCENES = {
  // accroche : Rayan fait la célébration de Mbappé… le ballon finit sur le parking
  hook: (u, t) => { CAM = {x: 0, y: 1.5, z: 5.6, pit: .03, f: 1450, cy: 1040}; drawScene(t, rieurs(t).filter(a => a.z > 15));
    const tir = u < 1.2;
    toonW(0, 9.2, rayan({mood: tir ? 'content' : u < 2.6 ? 'surpris' : 'neutre', arms: tir ? {l: 'down', r: 'down'} : u < 2.6 ? {l: 'shrug', r: 'shrug'} : {l: 'hip', r: 'hip'}}), t);
    if (u > .5 && u < 2.4){ const k = (u - .5)/1.9; soccer(560 + k*420, 1300 - k*1250 + k*k*200, 40 - k*20, t*12); }
    if (u > 2.6){ const k = ease(cl((u - 2.6)/.3, 0, 1)); X.save(); X.globalAlpha = k; rr(640, 560, 340, 110, 40, '#ef4444'); X.fillStyle = '#fff'; X.font = '400 66px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('0 BUT 💀', 810, 616); X.restore(); } },
  // le présentateur du JT (c'est Mehdi à l'écran : lui seul parle)
  plateau: (u, t) => { studioBg(t); toonW(0, 18.6, who('presentateur', {mood: 'neutre', talk: 'voice', arms: {l: 'down', r: u > .8 ? 'point' : 'down'}}), t); live(t); flash(t, ease(cl(u/.3, 0, 1))); },
  // la carte joueur façon FUT qui sort de l'appli
  carte: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.6)'; X.fillRect(0, 0, W, H);
    const k = ease(cl(u/.6, 0, 1)); sparkles(t, 540, 960); carte(IMGS.c89, 540, 760 + (1 - k)*900, .62 + .03*Math.sin(t*2), .04*Math.sin(t*1.5), 1, k); },
  // 89… ou 42 : la carte se retourne et c'est celle de Rayan
  flip: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.6)'; X.fillRect(0, 0, W, H);
    const f = cl((u - 1.45)/.4, 0, 1), sx = Math.abs(Math.cos(f*Math.PI)), img = f < .5 ? IMGS.c89 : IMGS.c42;
    if (f < .5) sparkles(t, 540, 760); carte(img, 540, 760, .62, f >= 1 ? .06*Math.sin(t*8)*cl(3 - u, 0, 1) : 0, Math.max(.02, sx), f < .5 ? 1 : 0);
    if (u > 2.1){ const k = ease(cl((u - 2.1)/.3, 0, 1)); X.save(); X.globalAlpha = k; X.translate(560, 300); X.rotate(-.1); X.scale(.6 + .4*k, .6 + .4*k); rr(-260, -70, 520, 140, 30, '#ef4444');
      X.fillStyle = '#fff'; X.font = '400 84px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('MISKINE 😭', 0, 4); X.restore(); } },
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H); holdHand(SK.clair, '#166534'); phoneKey(); },
  // le dernier de la ligue paie le grec
  grec: (u, t) => { CAM = {x: 0, y: 1.5, z: 5.6, pit: .03, f: 1450, cy: 1040}; drawScene(t, rieurs(t).filter(a => a.z > 15));
    toonW(-.75, 9.4, rayan({mood: 'triste', arms: {l: 'down', r: 'phone'}}), t); toonW(1.25, 10.2, who('ilyes', {mood: 'rire', look: -1, arms: {l: 'up', r: 'point'}}), t);
    const k = ease(cl(u/.35, 0, 1)); grec(560, 560 - (1 - k)*500, 1.05, t); },
  // un clic sur le lien et les potes débarquent au city
  lien: (u, t) => { CAM = {x: 0, y: 1.6, z: 5.2, pit: .03, f: 1450, cy: 1040}; const a1 = walkTo([-6, 13.5], [-1.6, 12.8], 0, 1.2, u), a2 = walkTo([6, 14], [1.8, 13.4], .2, 1.2, u);
    drawScene(t, rieurs(t).filter(a => a.z > 18));
    toonW(a1.x, a1.z, who('ilyes', {mood: 'rire', walk: a1.walking, look: 1, arms: a1.walking ? undefined : {l: 'up', r: 'down'}}), t);
    toonW(a2.x, a2.z, who('sofiane', {topType: 'sweat', top: '#a16207', pants: '#374151', mood: 'content', walk: a2.walking, look: -1}), t);
    toonW(0, 11.6, rayan({mood: u > 1.5 ? 'rire' : 'content', arms: u < 1.5 ? {l: 'down', r: 'phone'} : {l: 'up', r: 'up'}}), t); },
};
SCENES.appli.appli = true;
// affiche de fin inédite : les deux cartes en éventail, « C'EST QUOI TA NOTE ? »
const DATA_END = { card: (t) => {
  CAM = {x: 0, y: 6.5, z: -2, pit: .24, f: 1150, cy: 1050}; drawScene(t + 40, []); const e = ease(cl(t/.4, 0, 1)); X.fillStyle = `rgba(6,10,34,${.66*e})`; X.fillRect(0, 0, W, H);
  const s = ease(cl((t - .1)/.4, 0, 1)); carte(IMGS.c42, 380, 380, .36*s, -.18*s); carte(IMGS.c89, 700, 360, .4*s, .14*s, 1, .6);
  aText('C\'EST QUOI TA NOTE ? 👀', 540, 740, 82, '#ffffff', cl((t - .45)/.3, 0, 1)); aText('CRÉE TA LIGUE, HUMILIE TES POTES 🏆', 540, 840, 54, '#facc15', cl((t - .6)/.3, 0, 1));
  const k = ease(cl((t - .8)/.45, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 75*k, 1040 - 160*k, 150*k, 160*k); X.restore();
  X.save(); X.globalAlpha = cl((t - 1)/.35, 0, 1); const lw = 640, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 1060, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1250, '#16a34a', '#fff', cl((t - 1.2)/.3, 0, 1)); p('LIEN EN COMMENTAIRE ÉPINGLÉ ↓', 1355, '#facc15', '#111', cl((t - 1.35)/.3, 0, 1));
  badgeAt('📺 JT DU CITY N°3 BIENTÔT 👀', 1700, cl((t - 1.6)/.3, 0, 1)); } };
