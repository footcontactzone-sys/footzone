// Scènes « Avis de recherche : ballon disparu » (tout fabriqué)
function poster(x, y, s, t){ X.save(); X.translate(x, y); X.rotate(-.04 + .01*Math.sin(t*2)); X.scale(s, s);
  X.fillStyle = '#f5e6c4'; X.fillRect(-170, -230, 340, 460); X.strokeStyle = '#b08d57'; X.lineWidth = 6; X.strokeRect(-170, -230, 340, 460);
  X.fillStyle = '#7f1d1d'; X.font = '400 62px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('RECHERCHÉ', 0, -175);
  X.fillStyle = '#e7d3a8'; X.fillRect(-120, -125, 240, 200); X.restore(); X.save(); X.translate(x, y); X.rotate(-.04 + .01*Math.sin(t*2)); X.scale(s, s);
  soccer(0, -25, 78, .3); X.save(); X.globalAlpha = .25; X.fillStyle = '#7c5a2a'; X.fillRect(-120, -125, 240, 200); X.restore();
  X.fillStyle = '#3b2416'; X.font = '800 30px Inter'; X.fillText('BALLON BLANC', 0, 120); X.font = '600 24px Inter'; X.fillText('un peu dégonflé', 0, 158); X.fillStyle = '#7f1d1d'; X.font = '400 40px Anton'; X.fillText('RÉCOMPENSE : 1 KINDER', 0, 205); X.restore(); }
function bigBall(x, y, r, sq, t){ X.save(); X.translate(x, y); X.scale(1 + sq*.25, 1 - sq*.25); X.fillStyle = 'rgba(0,0,0,.35)'; X.beginPath(); X.ellipse(0, r*.98, r*1.05, r*.18, 0, 0, 7); X.fill();
  soccer(0, 0, r, .2 + .05*Math.sin(t*2)); X.restore(); }
/* ---- plans « anime » : contre-plongée au ras du sol, gros plan crampon/ballon, traits de vitesse ---- */
function speedLines(t, a = .6, cx = 540, cy = 960, radial = true){ X.save(); X.strokeStyle = `rgba(255,255,255,${a})`; X.lineCap = 'round';
  for (let i = 0; i < 46; i++){ const r = rnd(i*7 + 3), ang = r()*Math.PI*2, ph = (t*3.5 + r()) % 1, d0 = 420 + ph*700, L = 160 + r()*260;
    X.lineWidth = 3 + r()*7; X.beginPath(); X.moveTo(cx + Math.cos(ang)*d0, cy + Math.sin(ang)*d0); X.lineTo(cx + Math.cos(ang)*(d0 + L), cy + Math.sin(ang)*(d0 + L)); X.stroke(); } X.restore(); }
function hStreaks(t, a = .55){ X.save(); for (let i = 0; i < 30; i++){ const r = rnd(i*11 + 5), y = r()*H, x = W - ((t*2600 + r()*W*2) % (W*2)), L = 200 + r()*500; X.fillStyle = `rgba(255,255,255,${a*(.3 + r()*.7)})`; X.fillRect(x, y, L, 2 + r()*5); } X.restore(); }
function grassBits(t, x, y, n, spread, seed = 1){ for (let i = 0; i < n; i++){ const r = rnd(seed*31 + i), vx = (r() - .5)*spread, vy = -r()*spread*.8, life = (t*1.8 + r()) % 1;
  X.save(); X.translate(x + vx*life, y + vy*life + 900*life*life); X.rotate(r()*6 + life*8); X.fillStyle = r() > .5 ? '#22c55e' : '#15803d'; X.fillRect(-10, -3, 20, 6); X.restore(); } }
function lowCam(t, sh = 0){ CAM = {x: Math.sin(t*40)*sh, y: .32 + Math.sin(t*31)*sh*.5, z: 3.8, pit: -.05, f: 900, cy: 1050}; DARK = .2; drawScene(t, []); DARK = 0;
  const g = X.createLinearGradient(0, 1250, 0, H); g.addColorStop(0, '#1f8a46'); g.addColorStop(1, '#0f5a2c'); X.fillStyle = g; X.fillRect(0, 1250, W, H - 1250);
  for (let i = 0; i < 6; i++){ X.fillStyle = i % 2 ? 'rgba(255,255,255,.04)' : 'rgba(0,0,0,.05)'; X.fillRect(0, 1250 + i*120*(1 + i*.4), W, 120*(1 + i*.4)); } }
function bigLeg(x, y, s, ang, sockC, skin, bootC){ X.save(); X.translate(x, y); X.rotate(ang); X.scale(s, s);
  rr(-.42, -4.2, .84, 2.4, .35, skin); rr(-.46, -2.2, .92, 2.0, .3, sockC); rr(-.46, -2.2, .92, .25, .1, shade(sockC, .85)); X.restore();
  X.save(); X.translate(x, y); X.rotate(ang); bootSide(.55*s, .05*s, s*1.05, 1, bootC, true); X.restore(); }
/* plans d'action : toujours le perso EN ENTIER (jamais des jambes seules) */
function shotDribble(u, t){ lowCam(t, .03); hStreaks(t, .4);
  const ph = (u*2.6) % 1, touch = ph < .25 ? Math.sin(Math.PI*ph/.25) : 0, s = 132, cx = 470, cy = 430;
  X.fillStyle = 'rgba(0,0,0,.35)'; X.beginPath(); X.ellipse(cx, cy + 8.75*s, 2.2*s, .5*s, 0, 0, 7); X.fill();
  toon(cx, cy, s, who('karim', {mood: 'colere', walk: true, kick: touch*.45, bob: .05*Math.sin(t*14), arms: {l: 'down', r: 'down'}}), t);
  const bx = cx + 2.2*s + 25*touch, by = cy + 8.75*s - 85; X.fillStyle = 'rgba(0,0,0,.35)'; X.beginPath(); X.ellipse(bx, cy + 8.75*s + 8, 95, 20, 0, 0, 7); X.fill(); soccer(bx, by - 20*touch, 88, -u*14);
  grassBits(t, bx - 40, cy + 8.75*s, 12, 450, 2); }
function shotStrike(v, t){ const hit = .28, k = cl(v/hit, 0, 1), after = cl((v - hit)/.27, 0, 1);
  lowCam(t, v > hit ? .08*(1 - after) : 0); speedLines(t, .3 + .4*after, 760, 1500);
  const s = 132, cx = 430, cy = 430, kick = v < hit ? -.5 + 1.5*k*k : 1 - .3*after;
  X.fillStyle = 'rgba(0,0,0,.35)'; X.beginPath(); X.ellipse(cx, cy + 8.75*s, 2.2*s, .5*s, 0, 0, 7); X.fill();
  toon(cx, cy, s, who('karim', {mood: 'colere', kick, arms: {l: 'up', r: 'down'}, bob: 0}), t);
  const ix = cx + 3.3*s, iy = cy + 8.0*s;
  if (v > hit && after < .6){ X.save(); X.globalAlpha = 1 - after/.6; const g = X.createRadialGradient(ix, iy, 0, ix, iy, 480); g.addColorStop(0, 'rgba(255,255,255,.95)'); g.addColorStop(1, 'rgba(255,255,255,0)'); X.fillStyle = g; X.fillRect(0, 0, W, H);
    X.strokeStyle = '#fff'; X.lineWidth = 14*(1 - after); X.beginPath(); X.arc(ix, iy, 120 + after*600, 0, 7); X.stroke(); X.restore(); }
  const bx = ix + after*700, by = iy - after*1300, sq = v > hit ? (1 - after)*.35 : 0;
  X.save(); X.translate(bx, by); X.scale(1 - sq, 1 + sq); soccer(0, 0, 88*(1 - after*.5), -v*30); X.restore();
  if (v > hit) grassBits(v, ix, iy + 60, 26, 1200, 5); }
function shotFace(v, t){ X.fillStyle = '#1a0b0b'; X.fillRect(0, 0, W, H); const g = X.createRadialGradient(540, 760, 50, 540, 760, 1100); g.addColorStop(0, '#7f1d1d'); g.addColorStop(1, '#0b0505'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  speedLines(t, .45, 540, 760); const z = 1 + v*.25; toon(540 + Math.sin(t*50)*4, 820, 155*z, who('karim', {mood: 'colere', noLegs: true}), t);
  X.fillStyle = 'rgba(0,0,0,.25)'; X.fillRect(0, 0, W, 180); X.fillRect(0, H - 180, W, 180); }
const SCENES = {
  wanted: (u, t) => { CAM = {x: -10.5 + u*.15, y: 1.9, z: 26.5, pit: .03, f: 1300, cy: 1150}; drawScene(t, []); X.fillStyle = 'rgba(10,10,30,.25)'; X.fillRect(0, 0, W, H); poster(540, 820, 1.35 + u*.03, t); },
  ballon: (u, t) => { CAM = {x: 0, y: 1.4, z: 4 + u*.3, pit: .05, f: 1200, cy: 1150}; DARK = .25; drawScene(t, []); DARK = 0; bigBall(540, 1060, 190, .25 + .05*Math.sin(t*3), t); },
  noir: (u, t) => { DARK = cl((u - .9)/1.0, 0, 1); CAM = {x: 0, y: 1.4, z: 8.6, pit: .06, f: 1150, cy: 1000}; drawScene(t, []); const d = DARK; DARK = 0;
    toonW(-.85, 11.5, who('ilyes', {mood: d > .5 ? 'surpris' : 'content'}), t); toonW(.85, 12, who('karim', {mood: d > .5 ? 'surpris' : 'rire'}), t);
    if (d > 0){ X.fillStyle = `rgba(2,4,16,${.55*d})`; X.fillRect(0, 0, W, H); } },
  frappe: (u, t) => {
    if (u < 1.2) return shotDribble(u, t);
    if (u < 1.75) return shotStrike(u - 1.2, t);
    if (u < 2.35) return shotFace(u - 1.75, t);
    CAM = {x: -.6, y: 1.3, z: 7.4, pit: .02, f: 1300, cy: 1000}; DARK = .3; drawScene(t, []); DARK = 0; const v = u - 2.35;
    toonW(-.6, 10, who('karim', {mood: 'content', arms: {l: 'hip', r: 'point'}}), t);
    const k = cl(v/1.4, 0, 1); X.strokeStyle = 'rgba(255,255,255,.45)'; X.lineWidth = 12; X.beginPath(); X.moveTo(560, 1500); X.quadraticCurveTo(700, 600, 820 + 200*k, 200 - 150*k); X.stroke(); speedLines(t, .5, 900, 250);
    if (k < 1) bigBall(820 + 200*k, 200 - 150*k + 900*(1 - k)*(1 - k), 46*(1 - k*.8), 0, t); },
  rien: (u, t) => { CAM = {x: 0, y: 1.3, z: 7.6, pit: -.03, f: 1350, cy: 1000}; DARK = .75; drawScene(t, []); DARK = 0;
    toonW(-.62, 10.2, who('ilyes', {mood: 'surpris', look: .6}), t); toonW(.62, 10.5, who('rayan', {mood: 'surpris', look: -.6}), t); X.fillStyle = 'rgba(2,4,16,.25)'; X.fillRect(0, 0, W, H); },
  personne: (u, t) => { CAM = {x: .3, y: 1.35, z: 7.9, pit: .04, f: 1200, cy: 1000}; DARK = .6; drawScene(t, []); DARK = 0;
    toonW(-1.15, 11.2, who('ilyes', {mood: 'colere', look: 1, arms: {l: 'hip', r: 'hip'}}), t); toonW(0, 10.9, who('rayan', {mood: 'neutre', arms: {l: 'shrug', r: 'shrug'}}), t); toonW(1.15, 11.2, who('karim', {mood: 'triste', look: -1, arms: {l: 'down', r: 'shrug'}}), t);
    X.fillStyle = 'rgba(2,4,16,.3)'; X.fillRect(0, 0, W, H); },
  appli: (u, t) => { CAM = {x: 0, y: 3.4, z: 3.5, pit: .14, f: 1100, cy: 1250}; drawScene(t, []); X.fillStyle = 'rgba(5,8,20,.45)'; X.fillRect(0, 0, W, H); holdHand(SK.mat, '#f97316'); phoneKey(); },
  info: (u, t) => { CAM = {x: 0, y: 1.25, z: 7.5, pit: .02, f: 1300, cy: 1000}; drawScene(t, []); toonW(0, 10, who('karim', {mood: u < 1 ? 'neutre' : 'content', arms: {l: 'shrug', r: 'shrug'}}), t); },
};
SCENES.appli.appli = true;
const DATA_END = {l1: 'ENVOIE ÇA AU ROBERTO CARLOS', l2: 'DE TON QUARTIER', next: '🚨 AVIS DE RECHERCHE N°2 BIENTÔT 👀',
  bg: t => { CAM = {x: 0, y: 3.4, z: 3.2, pit: .13, f: 1150, cy: 1260}; drawScene(t, []); } };
