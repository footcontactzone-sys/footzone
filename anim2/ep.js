/* Habillage façon « Galères du city ép. 14 » + écrans d'appli + affiche de fin avec le VRAI logo.
   DATA (injecté) : {DUR, CAPS:[{a,b,w:[[mot, clé]]}], MEMES:[[a,b,key]], SHOTS:[[scene,a,b,opts]], BADGE, HOOK:[[ligne,couleur]], HOOK_T, NOTES:[[a,b,txt]], END:{...}, IMG:{key:dataURI}} */
const IMGS = {}; let IMGOK = false;
async function loadImgs(){ for (const [k, v] of Object.entries(DATA.IMG)){ const im = new Image(); im.src = v; await im.decode(); IMGS[k] = im; } IMGOK = true; }
function aText(s, x, y, size, col, al = 1, align = 'center'){ X.save(); X.globalAlpha = al; X.font = `400 ${size}px Anton`; X.textAlign = align; X.textBaseline = 'middle';
  X.shadowColor = 'rgba(0,0,0,.55)'; X.shadowBlur = size*.12; X.shadowOffsetY = size*.05; X.fillStyle = col; X.fillText(s, x, y); X.restore(); }
function badge(s){ X.save(); X.font = '800 34px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 56;
  X.fillStyle = 'rgba(30,20,70,.88)'; X.strokeStyle = 'rgba(168,85,247,.85)'; X.lineWidth = 4; X.beginPath(); X.roundRect(540 - w/2, 82, w, 62, 31); X.fill(); X.stroke();
  X.fillStyle = '#fff'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, 114); X.restore(); }
function capsDraw(t, y = 1250, k = 1){ const c = DATA.CAPS.find(c => t >= c.a && t < c.b); if (!c) return; const q = cl((t - c.a)/.1, 0, 1), sc = (1.12 - .12*q)*k;
  X.save(); X.translate(540, y); X.scale(sc, sc); X.font = '400 116px Anton'; X.textBaseline = 'middle'; X.textAlign = 'left';
  const sp = 30, ws = c.w, wd = ws.map(w => X.measureText(w[0]).width), tot = wd.reduce((a, b) => a + b, 0) + sp*(ws.length - 1); let x = -tot/2;
  ws.forEach((w, i) => { if (w[1]){ X.fillStyle = '#14b8a6'; X.beginPath(); X.roundRect(x - 16, -66, wd[i] + 32, 132, 14); X.fill(); }
    X.shadowColor = 'rgba(0,0,0,.6)'; X.shadowBlur = 14; X.shadowOffsetY = 5; X.fillStyle = '#fff'; X.fillText(w[0], x, 4); X.shadowColor = 'transparent'; x += wd[i] + sp; }); X.restore(); }
function notePill(s, y = 1400){ X.save(); let fs = 64; X.font = `400 ${fs}px Anton, "Noto Color Emoji"`; while (X.measureText(s).width + 90 > 1020 && fs > 36){ fs -= 2; X.font = `400 ${fs}px Anton, "Noto Color Emoji"`; } const w = X.measureText(s).width + 90; X.fillStyle = 'rgba(15,10,20,.9)'; X.strokeStyle = '#dc2626'; X.lineWidth = 6;
  X.beginPath(); X.roundRect(540 - w/2, y, w, 100, 50); X.fill(); X.stroke(); X.fillStyle = '#fff'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 52); X.restore(); }
/* ---------- téléphone + écrans de l'appli (dessinés, pas repris d'une vidéo) ---------- */
function phoneFrame(x, y, w, h, rot, inner){ X.save(); X.translate(x, y); X.rotate(rot); X.fillStyle = '#0b0f19'; X.beginPath(); X.roundRect(-w/2, -h/2, w, h, w*.13); X.fill();
  X.strokeStyle = '#334155'; X.lineWidth = 6; X.stroke(); X.save(); X.beginPath(); X.roundRect(-w/2 + 14, -h/2 + 14, w - 28, h - 28, w*.11); X.clip(); X.translate(-w/2 + 14, -h/2 + 14); inner(w - 28, h - 28); X.restore();
  X.fillStyle = '#000'; X.beginPath(); X.roundRect(-w*.15, -h/2 + 26, w*.3, 34, 17); X.fill(); X.restore(); }
const MAPPTS = Array.from({length: 34}, (_, i) => { const r = rnd(900 + i); return [r(), r(), [3, 5, 6, 9, 12, 14, 18, 22, 26, 29, 33, 49, 54, 101, 103, 15, 2, 8, 21, 66][i % 20]]; });
function appMap(w, h, t, o = {}){ X.fillStyle = '#0f172a'; X.fillRect(0, 0, w, h);
  X.strokeStyle = 'rgba(148,163,184,.12)'; X.lineWidth = 3; for (let i = 0; i < 9; i++){ X.beginPath(); X.moveTo(0, h*(i/9) + 30*Math.sin(i)); X.bezierCurveTo(w*.3, h*(i/9) - 40, w*.6, h*(i/9) + 50, w, h*(i/9)); X.stroke(); }
  X.strokeStyle = 'rgba(34,197,94,.45)'; X.lineWidth = 4; X.beginPath(); X.ellipse(w*.5, h*.48, w*.22, h*.17, .3, 0, 7); X.stroke();
  const z = 1 + (o.zoom || 0); MAPPTS.forEach(([px, py, n], i) => { const x = w*.5 + (px - .5)*w*.95*z, y = h*.52 + (py - .5)*h*.7*z; if (x < 10 || x > w - 10 || y < 120 || y > h - 120) return;
    const r = 18 + Math.min(16, n*.15), pop = cl((t*3 - i*.06), 0, 1); if (pop <= 0) return; X.fillStyle = n > 40 ? '#22c55e' : '#16a34a'; X.globalAlpha = .9*pop; X.beginPath(); X.arc(x, y, r*pop, 0, 7); X.fill();
    X.strokeStyle = '#bbf7d0'; X.lineWidth = 2; X.stroke(); X.globalAlpha = pop; X.fillStyle = '#fff'; X.font = `800 ${r*.85}px Inter`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(n, x, y + 1); X.globalAlpha = 1; });
  X.fillStyle = 'rgba(30,41,59,.95)'; X.beginPath(); X.roundRect(20, 70, w - 40, 64, 32); X.fill(); X.fillStyle = '#94a3b8'; X.font = '600 26px Inter'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.fillText('🔍  Chercher un terrain…', 44, 102);
  ['Tous', 'City', 'Club', 'Univ.'].forEach((c, i) => { const x = 22 + i*118; X.fillStyle = i ? 'rgba(30,41,59,.95)' : '#f8fafc'; X.beginPath(); X.roundRect(x, 150, 108, 46, 23); X.fill(); X.fillStyle = i ? '#e2e8f0' : '#0f172a'; X.font = '700 22px Inter'; X.textAlign = 'center'; X.fillText(c, x + 54, 174); });
  X.fillStyle = '#22c55e'; X.beginPath(); X.arc(w - 64, h - 170, 40, 0, 7); X.fill(); X.fillStyle = '#fff'; X.font = '900 48px Inter'; X.textAlign = 'center'; X.fillText('+', w - 64, h - 168);
  X.fillStyle = 'rgba(15,23,42,.96)'; X.beginPath(); X.roundRect(w*.08, h - 96, w*.84, 70, 35); X.fill(); ['📍', '💬', '🎬', '📰', '🏆'].forEach((e, i) => { X.font = '30px "Noto Color Emoji"'; X.textAlign = 'center'; X.fillText(e, w*.17 + i*w*.165, h - 60); });
  if (o.pin){ const k = ease(cl(o.pin, 0, 1)); X.save(); X.translate(w*.56, h*.47 - 40*(1 - k)); X.globalAlpha = k; X.drawImage(IMGS.pin, -45, -95, 90, 95); X.restore(); } }
function notif(w, y, title, body, al){ X.save(); X.globalAlpha = al; X.fillStyle = 'rgba(30,41,59,.97)'; X.beginPath(); X.roundRect(16, y, w - 32, 104, 24); X.fill();
  X.drawImage(IMGS.pin, 34, y + 20, 44, 46); X.fillStyle = '#94a3b8'; X.font = '700 22px Inter'; X.textAlign = 'left'; X.textBaseline = 'middle'; X.fillText('FootZone · maintenant', 92, y + 32);
  X.fillStyle = '#fff'; X.font = '800 25px Inter, "Noto Color Emoji"'; X.fillText(title, 92, y + 64); X.fillStyle = '#cbd5e1'; X.font = '600 21px Inter'; X.fillText(body, 92, y + 90); X.restore(); }
function hand(x, y, s, skin, sleeve){ X.save(); X.translate(x, y); X.scale(s, s); X.lineCap = 'round';
  X.strokeStyle = sleeve || '#f97316'; X.lineWidth = 260; X.beginPath(); X.moveTo(-520, 900); X.lineTo(-330, 620); X.stroke();
  X.strokeStyle = skin; X.lineWidth = 210; X.beginPath(); X.moveTo(-330, 620); X.lineTo(-40, 160); X.stroke();
  X.fillStyle = skin; X.beginPath(); X.ellipse(30, 40, 200, 230, -.5, 0, 7); X.fill(); X.restore(); }
function fingers(x, y, s, skin){ X.save(); X.translate(x, y); X.scale(s, s); for (let i = 0; i < 4; i++){ X.fillStyle = skin; X.beginPath(); X.roundRect(205 - i*8, -330 + i*100, 105, 78, 39); X.fill(); X.fillStyle = shade(skin, .86); X.beginPath(); X.roundRect(215 - i*8, -280 + i*100, 85, 16, 8); X.fill(); }
  X.fillStyle = skin; X.save(); X.translate(-215, -60); X.rotate(-.35); X.beginPath(); X.roundRect(-50, -170, 100, 260, 50); X.fill(); X.restore(); X.restore(); }
/* ---------- affiche de fin : VRAI logo ---------- */
function endCardEp(t, E){ E.bg(t); const e = ease(cl(t/.5, 0, 1)); X.fillStyle = `rgba(6,8,30,${.5*e})`; X.fillRect(0, 0, W, H);
  aText(E.l1, 540, 330, 96, '#ffffff', e); aText(E.l2, 540, 440, 84, '#facc15', cl((t - .3)/.4, 0, 1));
  const k = ease(cl((t - .4)/.5, 0, 1)); X.save(); X.globalAlpha = k; X.drawImage(IMGS.pin, 540 - 95*k, 760 - 200*k, 190*k, 200*k); X.restore();
  X.save(); X.globalAlpha = cl((t - .6)/.4, 0, 1); const lw = 820, lh = lw*127/795; X.drawImage(IMGS.word, 540 - lw/2, 800, lw, lh); X.restore();
  const p = (s, y, bg, fg, a) => { X.save(); X.globalAlpha = a; X.font = '900 44px Inter'; const w = X.measureText(s).width + 70; X.fillStyle = bg; X.beginPath(); X.roundRect(540 - w/2, y - 38, w, 76, 38); X.fill(); X.fillStyle = fg; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); };
  p('FOOTZONE.APP', 1030, '#16a34a', '#fff', cl((t - .9)/.3, 0, 1)); p('LIEN EN COMMENTAIRE ÉPINGLÉ ↓', 1135, '#facc15', '#111', cl((t - 1.1)/.3, 0, 1));
  X.save(); X.globalAlpha = cl((t - 1.3)/.3, 0, 1); X.font = '700 36px Inter'; X.fillStyle = '#e2e8f0'; X.textAlign = 'center'; X.fillText("L'appli vient de sortir : sois parmi les premiers", 540, 1225); X.restore();
  badgeAt(E.next, 1700, cl((t - 1.6)/.3, 0, 1)); }
function badgeAt(s, y, al){ X.save(); X.globalAlpha = al; X.font = '800 42px Inter, "Noto Color Emoji"'; const w = X.measureText(s).width + 70; X.fillStyle = 'rgba(30,20,70,.92)'; X.strokeStyle = 'rgba(168,85,247,.85)'; X.lineWidth = 4;
  X.beginPath(); X.roundRect(540 - w/2, y - 40, w, 80, 40); X.fill(); X.stroke(); X.fillStyle = '#fff'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 540, y + 2); X.restore(); }
function memeDraw(t){ const m = DATA.MEMES.find(m => t >= m[0] && t < m[1]); if (!m) return false; const im = IMGS[m[2]], u = t - m[0], z = 1 + .04*Math.min(1, u/2) + .06*Math.max(0, 1 - u/.1);
  const sb = Math.max(W/im.width, H/im.height)*1.1; X.save(); X.filter = 'blur(40px) brightness(.45)'; X.drawImage(im, (W - im.width*sb)/2, (H - im.height*sb)/2, im.width*sb, im.height*sb); X.restore();
  const s = W/im.width*z; X.drawImage(im, (W - im.width*s)/2, (H - im.height*s)/2 - 60, im.width*s, im.height*s); return true; }
// bandeau footzone.app visible pendant toute la vidéo (même ceux qui zappent à 4 s voient le nom)
function footBanner(){ X.save(); X.font = '900 32px Inter, "Noto Color Emoji"'; const s = '📍 footzone.app', w = X.measureText(s).width + 44; X.fillStyle = 'rgba(22,163,74,.95)'; X.beginPath(); X.roundRect(1040 - w, 168, w, 60, 30); X.fill();
  X.fillStyle = '#fff'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(s, 1040 - w/2, 199); X.restore(); }
/* ---------- image complète ---------- */
function frame(t){ X.setTransform(1, 0, 0, 1, 0, 0); if (memeDraw(t)) return;
  const sh = DATA.SHOTS.find(s => t >= s[1] && t < s[2]) || DATA.SHOTS[DATA.SHOTS.length - 1]; const u = t - sh[1];
  if (sh[0] === 'END'){ if (DATA_END.card) DATA_END.card(u); else endCardEp(u, DATA_END); return; }
  // 1re image : coup de zoom + secousse pour accrocher tout de suite (règle : action dès la 1re seconde)
  const pz = Math.max(0, 1 - t/.4); if (pz > 0){ const z = 1 + .1*pz*pz; X.setTransform(z, 0, 0, z, 540*(1 - z) + Math.sin(t*90)*14*pz, 960*(1 - z) + Math.cos(t*77)*10*pz); }
  SCENES[sh[0]](u, t, sh[3] || {}); X.setTransform(1, 0, 0, 1, 0, 0);
  if (DATA.BADGE) badge(DATA.BADGE);
  // titre d'accroche : visible dès la 1re image (pas de fondu), qui « tape » puis se pose, taille ajustée à l'écran
  if (t < DATA.HOOK_T){ const a = cl((DATA.HOOK_T - t)/.25, 0, 1), pop = 1 + .25*Math.max(0, 1 - t/.18);
    DATA.HOOK.forEach(([s, c], i) => { X.save(); X.font = '400 128px Anton, "Noto Color Emoji"'; const w = X.measureText(s).width, sz = Math.min(128, 128*800/Math.max(1, w)); X.restore();
      X.save(); X.translate(540, 340 + i*125); X.scale(pop, pop); aText(s, 0, 0, sz, c, a); X.restore(); }); }
  footBanner();
  // flash blanc sur chaque « snipe »
  const fl = (DATA.FLASH || []).find(f => t >= f && t < f + .3); if (fl != null){ X.fillStyle = `rgba(255,255,255,${.85*(1 - (t - fl)/.3)})`; X.fillRect(0, 0, W, H); }
  if (SCENES[sh[0]].appli) { X.save(); X.font = '800 30px Inter, "Noto Color Emoji"'; X.fillStyle = 'rgba(15,23,42,.9)'; X.beginPath(); X.roundRect(40, 170, 250, 56, 28); X.fill(); X.fillStyle = '#86efac'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('📱 VUE APPLI', 165, 199); X.restore(); }
  // pendant la vraie vidéo de l'appli : textes au-dessus et en dessous du téléphone, jamais sur l'écran
  const ap = !!SCENES[sh[0]].appli; const n = (DATA.NOTES || []).find(n => t >= n[0] && t < n[1]); if (n) notePill(n[2], ap ? 1640 : 1400);
  capsDraw(t, ap ? 335 : 1250, ap ? .72 : 1); }

/* ---------- parole : la bouche bouge quand Mehdi parle ---------- */
function speaking(t){ return (DATA.W || []).some(w => t >= w[0] && t <= w[1]); }
/* ---------- téléphone dont l'écran est remplacé au montage par la VRAIE vidéo de l'appli (zone verte #00ff00) ---------- */
const APPRECT = {x: 270, y: 430, w: 540, h: 1150};
function phoneKey(){ const r = APPRECT; X.fillStyle = '#0b0f19'; X.beginPath(); X.roundRect(r.x - 22, r.y - 22, r.w + 44, r.h + 44, 70); X.fill(); X.strokeStyle = '#475569'; X.lineWidth = 5; X.stroke();
  X.fillStyle = '#00ff00'; X.beginPath(); X.roundRect(r.x, r.y, r.w, r.h, 52); X.fill(); }
function holdHand(skin, sleeve){ X.save(); X.lineCap = 'round'; X.strokeStyle = sleeve; X.lineWidth = 230; X.beginPath(); X.moveTo(300, 2300); X.lineTo(420, 1900); X.stroke();
  X.strokeStyle = skin; X.lineWidth = 190; X.beginPath(); X.moveTo(420, 1900); X.lineTo(500, 1640); X.stroke();
  X.fillStyle = skin; X.beginPath(); X.ellipse(540, 1600, 240, 120, 0, 0, 7); X.fill();
  for (let i = 0; i < 3; i++){ X.beginPath(); X.roundRect(815, 1280 + i*95, 70, 82, 35); X.fill(); X.fillStyle = shade(skin, .86); X.fillRect(815, 1318 + i*95, 30, 10); X.fillStyle = skin; }
  X.beginPath(); X.roundRect(190, 1300, 72, 200, 36); X.fill(); X.restore(); }
/* ---------- perso posé dans le décor 3D : pieds au sol, ombre, taille selon la distance ; marche d'un point à un autre ---------- */
function toonW(x, z, P, t, h = 1.78){ const p = P_(x, 0, z); if (!p) return; const s = p[2]*h/9.8, fy = p[1];
  X.fillStyle = 'rgba(0,0,0,.32)'; X.beginPath(); X.ellipse(p[0], fy, 1.9*s, .45*s, 0, 0, 7); X.fill();
  toon(p[0], fy - 8.66*s, s, P, t); }
const P_ = (x, y, z) => P(x, y, z);
function walkTo(a, b, t0, dur, t){ const k = cl((t - t0)/dur, 0, 1), e = ease(k); return {x: lerp(a[0], b[0], e), z: lerp(a[1], b[1], e), walking: k > 0 && k < 1}; }
