// Scènes « Avis de recherche : ballon disparu » (tout fabriqué)
function poster(x, y, s, t){ X.save(); X.translate(x, y); X.rotate(-.04 + .01*Math.sin(t*2)); X.scale(s, s);
  X.fillStyle = '#f5e6c4'; X.fillRect(-170, -230, 340, 460); X.strokeStyle = '#b08d57'; X.lineWidth = 6; X.strokeRect(-170, -230, 340, 460);
  X.fillStyle = '#7f1d1d'; X.font = '400 62px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('RECHERCHÉ', 0, -175);
  X.fillStyle = '#e7d3a8'; X.fillRect(-120, -125, 240, 200); X.restore(); X.save(); X.translate(x, y); X.rotate(-.04 + .01*Math.sin(t*2)); X.scale(s, s);
  soccer(0, -25, 78, .3); X.save(); X.globalAlpha = .25; X.fillStyle = '#7c5a2a'; X.fillRect(-120, -125, 240, 200); X.restore();
  X.fillStyle = '#3b2416'; X.font = '800 30px Inter'; X.fillText('BALLON BLANC', 0, 120); X.font = '600 24px Inter'; X.fillText('un peu dégonflé', 0, 158); X.fillStyle = '#7f1d1d'; X.font = '400 40px Anton'; X.fillText('RÉCOMPENSE : 1 KINDER', 0, 205); X.restore(); }
function bigBall(x, y, r, sq, t){ X.save(); X.translate(x, y); X.scale(1 + sq*.25, 1 - sq*.25); X.fillStyle = 'rgba(0,0,0,.35)'; X.beginPath(); X.ellipse(0, r*.98, r*1.05, r*.18, 0, 0, 7); X.fill();
  soccer(0, 0, r, .2 + .05*Math.sin(t*2)); X.restore(); }
const SCENES = {
  wanted: (u, t) => { CAM = {x: -10.5 + u*.15, y: 1.9, z: 26.5, pit: .03, f: 1300, cy: 1150}; drawScene(t, []); X.fillStyle = 'rgba(10,10,30,.25)'; X.fillRect(0, 0, W, H); poster(540, 820, 1.35 + u*.03, t); },
  ballon: (u, t) => { CAM = {x: 0, y: 1.4, z: 4 + u*.3, pit: .05, f: 1200, cy: 1150}; DARK = .25; drawScene(t, []); DARK = 0; bigBall(540, 1060, 190, .25 + .05*Math.sin(t*3), t); },
  noir: (u, t) => { DARK = cl((u - .9)/1.0, 0, 1); CAM = {x: 0, y: 1.4, z: 8.6, pit: .06, f: 1150, cy: 1000}; drawScene(t, []); const d = DARK; DARK = 0;
    toonW(-.85, 11.5, who('ilyes', {mood: d > .5 ? 'surpris' : 'content', talk: 'voice'}), t); toonW(.85, 12, who('karim', {mood: d > .5 ? 'surpris' : 'rire'}), t);
    if (d > 0){ X.fillStyle = `rgba(2,4,16,${.55*d})`; X.fillRect(0, 0, W, H); } },
  frappe: (u, t) => { CAM = {x: -.6, y: 1.3, z: 7.4, pit: .02, f: 1300, cy: 1000}; DARK = .3; drawScene(t, []); DARK = 0;
    const w = walkTo([-5.5, 11], [-.6, 10], 0, 1.2, u); toonW(w.x, w.z, who('karim', {mood: u < 1.2 ? 'colere' : 'content', talk: 'voice', walk: w.walking, look: w.look, arms: {l: 'hip', r: u > 1.2 ? 'point' : 'hip'}}), t);
    if (u > .6){ const k = cl((u - .6)/1.4, 0, 1); X.strokeStyle = 'rgba(255,255,255,.5)'; X.lineWidth = 10; X.beginPath(); X.moveTo(980, 1600); X.quadraticCurveTo(900, 500, 820 + 200*k, 200 - 150*k); X.stroke(); if (k < 1) bigBall(820 + 200*k, 200 - 150*k + 1400*(1 - k)*(1 - k), 40*(1 - k*.8), 0, t); } },
  rien: (u, t) => { CAM = {x: 0, y: 1.3, z: 7.6, pit: -.03, f: 1350, cy: 1000}; DARK = .75; drawScene(t, []); DARK = 0;
    toonW(-.62, 10.2, who('ilyes', {mood: 'surpris', look: .6, talk: 'voice'}), t); toonW(.62, 10.5, who('rayan', {mood: 'surpris', look: -.6}), t); X.fillStyle = 'rgba(2,4,16,.25)'; X.fillRect(0, 0, W, H); },
  personne: (u, t) => { CAM = {x: .3, y: 1.35, z: 7.9, pit: .04, f: 1200, cy: 1000}; DARK = .6; drawScene(t, []); DARK = 0;
    toonW(-1.15, 11.2, who('ilyes', {mood: 'colere', look: 1, arms: {l: 'hip', r: 'hip'}}), t); toonW(0, 10.9, who('rayan', {mood: 'neutre', talk: 'voice', arms: {l: 'shrug', r: 'shrug'}}), t); toonW(1.15, 11.2, who('karim', {mood: 'triste', look: -1, arms: {l: 'down', r: 'shrug'}}), t);
    X.fillStyle = 'rgba(2,4,16,.3)'; X.fillRect(0, 0, W, H); },
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#f97316'); phoneKey(); },
  info: (u, t) => { CAM = {x: 0, y: 1.25, z: 7.5, pit: .02, f: 1300, cy: 1000}; drawScene(t, []); toonW(0, 10, who('karim', {mood: u < 1 ? 'neutre' : 'content', talk: 'voice', arms: {l: 'shrug', r: 'shrug'}}), t); },
};
SCENES.appli.appli = true;
const DATA_END = {l1: 'ENVOIE ÇA AU ROBERTO CARLOS', l2: 'DE TON QUARTIER', next: '🚨 AVIS DE RECHERCHE N°2 BIENTÔT 👀',
  bg: t => { CAM = {x: 0, y: 3.4, z: 3.2, pit: .13, f: 1150, cy: 1260}; drawScene(t, []); } };
