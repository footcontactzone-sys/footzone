/* Persos détaillés façon « Galères du city ép. 14 » : vectoriel plat avec ombres douces, gros plans.
   toon(cx, cy, s, P, t) : cx,cy = position du haut de la tête à l'écran (px), s = taille d'une « unité » (≈ hauteur tête/2).
   P = {skin, hair, hc, top, topType:'maillot'|'sweat'|'tee', num, shorts, socks, mood, talk, look, arms:{l,r}, phone, walk, bob}
   Identité STABLE : toujours passer le même P pour un même perso. */
const SK = {clair: '#f1c9a5', mat: '#d9a273', brun: '#a86b43', fonce: '#6b4228', ebene: '#4a2c1a'};
function dk(hex, k = .82){ return shade(hex, k); }
function rr(x, y, w, h, r, c){ X.fillStyle = c; X.beginPath(); X.roundRect(x, y, w, h, r); X.fill(); }
function el(x, y, rx, ry, c, a0 = 0, a1 = 7){ X.fillStyle = c; X.beginPath(); X.ellipse(x, y, rx, ry, 0, a0, a1); X.fill(); }
function toon(cx, cy, s, P, t){
  X.save(); X.translate(cx, cy + (P.bob ?? Math.sin(t*2.2 + (P.seed || 0))*.03)*s); X.scale(s, s); X.lineJoin = 'round'; X.lineCap = 'round';
  const skin = P.skin, skD = dk(skin, .8), top = P.top, topD = dk(top, .78), topL = shade(top, 1.12);
  const wk = P.walk ? Math.sin(t*7) : 0;
  // ---- jambes (si visibles)
  if (!P.noLegs){
    for (const sd of [-1, 1]){ const sw = wk*sd*.25; X.save(); X.translate(sd*.55, 5.6); X.rotate(sw);
      if (P.pants){ X.fillStyle = P.pants; X.beginPath(); X.moveTo(-.42, -.2); X.lineTo(.42, -.2); X.lineTo(.3, 2.5); X.lineTo(-.3, 2.5); X.closePath(); X.fill(); X.fillStyle = dk(P.pants, .82); X.beginPath(); X.moveTo(.08, -.2); X.lineTo(.42, -.2); X.lineTo(.3, 2.5); X.lineTo(.1, 2.5); X.fill(); rr(-.33, 2.38, .66, .3, .1, dk(P.pants, .7)); X.strokeStyle = 'rgba(255,255,255,.5)'; X.lineWidth = .06; X.beginPath(); X.moveTo(-.4, .1); X.lineTo(-.29, 2.35); X.stroke(); } else { rr(-.32, 0, .64, 1.5, .2, skin); rr(-.32, 1.15, .64, .2, .05, skD);
      rr(-.36, 1.45, .72, 1.25, .2, P.socks || '#f8fafc'); rr(-.36, 1.45, .72, .18, .05, dk(P.socks || '#f8fafc', .85)); }
      el(.08*sd, 2.82, .55, .26, '#111827'); rr(-.45, 2.7, .95, .14, .07, '#f8fafc'); X.restore(); }
    // short
    X.fillStyle = P.pants || P.shorts || '#111827'; X.beginPath(); X.moveTo(-1.25, 4.3); X.lineTo(1.25, 4.3); X.lineTo(1.35, 5.9); X.lineTo(.12, 5.9); X.lineTo(0, 5.2); X.lineTo(-.12, 5.9); X.lineTo(-1.35, 5.9); X.closePath(); X.fill();
    X.fillStyle = 'rgba(255,255,255,.08)'; X.fillRect(-1.25, 4.3, 2.5, .2); }
  // ---- bras arrière (gauche écran = bras droit du perso)
  const arm = (sd, pose) => { X.save(); X.translate(sd*1.28, 1.55);
    let a = -.1*sd; if (pose === 'up') a = sd*-2.6 + .25*Math.sin(t*9); else if (pose === 'shrug') a = -sd*.55; else if (pose === 'hip') a = -sd*.65; else if (pose === 'point') a = sd*-1.35; else if (pose === 'phone') a = sd*.35; else a += P.walk ? -wk*sd*.3 : .03*Math.sin(t*2 + sd);
    X.rotate(a); rr(-.38, -.1, .76, 1.25, .35, top); rr(.05*sd, -.1, .33, 1.2, .3, sd > 0 ? topD : topL);
    let fa = 0; if (pose === 'shrug') fa = -sd*1.7; if (pose === 'hip') fa = sd*1.35; if (pose === 'phone') fa = -sd*2.3; X.translate(0, 1.05); X.rotate(fa);
    if (P.topType === 'sweat'){ rr(-.32, 0, .64, 1.45, .28, top); rr(.02, 0, .3, 1.4, .22, topD); rr(-.3, 1.3, .6, .2, .08, topD); } else { rr(-.27, 0, .54, 1.55, .26, skin); rr(.0, 0, .25, 1.5, .2, skD + '55'); } el(0, 1.6, .33, .36, skin); if (pose === 'point'){ rr(-.08, 1.6, .16, .55, .08, skin); } if (pose === 'phone'){ X.save(); X.translate(0, 1.75); X.rotate(-fa - a + .1*sd); rr(-.38, -.72, .76, 1.36, .12, '#0f172a'); rr(-.32, -.65, .64, 1.22, .09, '#1e293b'); rr(-.32, -.65, .64, .3, .09, '#22c55e'); for (let q = 0; q < 3; q++) rr(-.26, -.25 + q*.3, .52, .2, .05, '#334155'); el(0, .15, .3, .2, skin); X.restore(); } X.restore(); };
  const AL = (P.arms && P.arms.l) || 'down', AR = (P.arms && P.arms.r) || 'down';
  // ---- torse
  X.fillStyle = top; X.beginPath(); X.moveTo(-1.35, 1.25); X.quadraticCurveTo(-1.55, 1.4, -1.45, 2.2); X.lineTo(-1.3, 4.45); X.lineTo(1.3, 4.45); X.lineTo(1.45, 2.2); X.quadraticCurveTo(1.55, 1.4, 1.35, 1.25); X.quadraticCurveTo(0, .95, -1.35, 1.25); X.fill();
  X.fillStyle = topD; X.beginPath(); X.moveTo(.55, 1.15); X.quadraticCurveTo(1.55, 1.3, 1.45, 2.2); X.lineTo(1.3, 4.45); X.lineTo(.75, 4.45); X.quadraticCurveTo(.95, 2.8, .55, 1.15); X.fill();
  if (P.topType === 'sweat'){ X.strokeStyle = topD; X.lineWidth = .12; X.beginPath(); X.moveTo(-.7, 3.1); X.lineTo(.7, 3.1); X.lineTo(.85, 4.0); X.lineTo(-.85, 4.0); X.closePath(); X.stroke(); X.beginPath(); X.moveTo(-.25, 1.15); X.lineTo(-.3, 2.2); X.moveTo(.25, 1.15); X.lineTo(.3, 2.2); X.stroke(); rr(-1.4, 4.2, 2.8, .3, .1, topD); }
  else { X.fillStyle = topL; X.beginPath(); X.moveTo(-.45, 1.1); X.lineTo(0, 1.7); X.lineTo(.45, 1.1); X.closePath(); X.fill(); X.fillStyle = skin; X.beginPath(); X.moveTo(-.32, 1.08); X.lineTo(0, 1.55); X.lineTo(.32, 1.08); X.closePath(); X.fill();
    if (P.num){ X.fillStyle = 'rgba(255,255,255,.92)'; X.font = '400 1.15px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(P.num, -.1, 2.9); } }
  arm(-1, AL); arm(1, AR);
  // ---- cou + tête
  rr(-.38, .55, .76, .75, .2, skD);
  const lk = (P.look || 0)*.12;
  X.save(); X.translate(lk*.5, 0);
  if (P.hair === 'locs'){ X.fillStyle = P.hc; for (let i = -5; i <= 5; i++){ rr(i*.17 - .07, -.9, .15, 2.1 - Math.abs(i)*.06, .07, P.hc); } }
  if (P.hair === 'afro'){ el(0, -.85, 1.25, 1.05, P.hc); }
  el(-.92, .02, .2, .3, skin); el(.92, .02, .2, .3, skin); el(-.92, .04, .1, .16, skD); el(.92, .04, .1, .16, skD);
  el(0, 0, .95, 1.12, skin); X.fillStyle = skD + '40'; X.beginPath(); X.ellipse(.15, .15, .78, .95, 0, -.6, 1.9); X.fill();
  hair2(P);
  face2(P, t, lk);
  X.restore();
  X.restore(); }
function hair2(P){ const c = P.hc, h = P.hair;
  if (h === 'court' || h === 'fade'){ X.fillStyle = c; X.beginPath(); X.moveTo(-.95, -.05); X.quadraticCurveTo(-1.0, -1.2, 0, -1.2); X.quadraticCurveTo(1.0, -1.2, .95, -.05); X.quadraticCurveTo(.75, -.55, .3, -.62); X.quadraticCurveTo(-.4, -.5, -.95, -.05); X.fill();
    if (h === 'fade'){ X.fillStyle = c + '66'; X.fillRect(-.95, -.25, .25, .45); X.fillRect(.7, -.25, .25, .45); } }
  if (h === 'boucles'){ X.fillStyle = c; for (let i = 0; i < 11; i++){ const a = Math.PI + i*Math.PI/10; el(Math.cos(a)*.85, -.35 + Math.sin(a)*.8, .26, .26, c); } el(0, -.75, .8, .45, c); }
  if (h === 'afro'){ X.fillStyle = c; el(0, -.7, 1.08, .62, c); }
  if (h === 'locs'){ el(0, -.72, 1.0, .55, P.hc); }
  if (h === 'casquette'){ const cc = P.cap || '#111827'; X.fillStyle = cc; X.beginPath(); X.moveTo(-1.0, -.38); X.quadraticCurveTo(-1.02, -1.3, 0, -1.32); X.quadraticCurveTo(1.02, -1.3, 1.0, -.38); X.closePath(); X.fill();
    X.fillStyle = shade(cc, 1.35); X.beginPath(); X.moveTo(-.12, -1.3); X.lineTo(.12, -1.3); X.lineTo(.08, -.42); X.lineTo(-.08, -.42); X.fill(); el(0, -1.3, .1, .06, shade(cc, 1.5));
    X.fillStyle = shade(cc, .7); X.beginPath(); X.moveTo(-1.05, -.4); X.quadraticCurveTo(0, -.62, 1.05, -.4); X.quadraticCurveTo(1.0, -.12, 0, -.2); X.quadraticCurveTo(-1.0, -.12, -1.05, -.4); X.fill();
    if (P.capLogo){ el(-.45, -.85, .16, .16, '#22c55e'); } }
  if (h === 'queue'){ X.fillStyle = c; X.beginPath(); X.moveTo(-.98, .2); X.quadraticCurveTo(-1.05, -1.25, 0, -1.22); X.quadraticCurveTo(1.05, -1.25, .98, .2); X.quadraticCurveTo(.6, -.6, 0, -.65); X.quadraticCurveTo(-.6, -.6, -.98, .2); X.fill(); }
  if (h === 'rase'){ el(0, -.55, .93, .62, c + '55', Math.PI, 0); } }
function face2(P, t, lk){ const m = P.mood || 'neutre', talk = (P.talk === 'voice' ? (typeof speaking === 'function' && speaking(t)) : P.talk) ? Math.abs(Math.sin(t*13 + (P.seed || 0)))*.24 : 0, blink = ((t + (P.seed || 0)*.37) % 3.7) < .1;
  const bc = dk(P.hc === '#f8fafc' ? '#444' : P.hc, .7);
  // sourcils
  X.strokeStyle = '#1b120d'; X.lineWidth = .14; const by = -.3;
  const bro = {colere: [.16, -.12], triste: [-.12, .1], surpris: [-.12, -.12], neutre: [0, 0], content: [-.04, -.04], rire: [-.06, -.06]}[m] || [0, 0];
  for (const sd of [-1, 1]){ X.beginPath(); X.moveTo(sd*.58 + lk, by + (sd < 0 ? -bro[0]*-1 : bro[0]*-1)*0 + bro[1] - (m === 'colere' ? -.0 : 0)); X.lineTo(sd*.18 + lk, by + bro[0] + bro[1]); X.stroke(); }
  // yeux
  for (const sd of [-1, 1]){ const ex = sd*.36 + lk, ey = -.02;
    if (blink || m === 'rire'){ X.lineWidth = .08; X.beginPath(); X.arc(ex, ey + (m === 'rire' ? .05 : 0), .14, m === 'rire' ? Math.PI*1.1 : .2, m === 'rire' ? -Math.PI*.1 : Math.PI - .2, m === 'rire'); X.stroke(); continue; }
    el(ex, ey, .17, m === 'surpris' ? .2 : .15, '#fff'); el(ex + lk*.6, ey + .01, .09, .1, '#1b120d'); el(ex + lk*.6 + .03, ey - .03, .03, .03, '#fff'); }
  // nez
  X.strokeStyle = dk(P.skin, .62); X.lineWidth = .07; X.beginPath(); X.moveTo(lk + .02, .05); X.quadraticCurveTo(lk + .14, .32, lk - .02, .38); X.stroke();
  // bouche
  const my = .62; X.fillStyle = '#5b1a1a'; X.strokeStyle = '#3b1010'; X.lineWidth = .08;
  if (talk > .04 && m !== 'rire'){ el(lk, my, .2, .04 + talk*.5, '#5b1a1a'); el(lk, my + .08 + talk*.3, .1, .04, '#e05a5a'); }
  else if (m === 'colere'){ X.beginPath(); X.arc(lk, my + .14, .2, Math.PI + .5, -.5); X.stroke(); }
  else if (m === 'triste'){ X.beginPath(); X.arc(lk, my + .18, .18, Math.PI + .6, -.6); X.stroke(); }
  else if (m === 'surpris'){ el(lk, my, .14, .2, '#5b1a1a'); }
  else if (m === 'rire'){ X.beginPath(); X.moveTo(lk - .32, my - .06); X.quadraticCurveTo(lk, my + .42, lk + .32, my - .06); X.closePath(); X.fill(); el(lk, my + .02, .22, .06, '#fff'); }
  else if (talk > .04){ el(lk, my, .2, .04 + talk*.5, '#5b1a1a'); el(lk, my + .08 + talk*.3, .1, .04, '#e05a5a'); }
  else if (m === 'content'){ X.beginPath(); X.arc(lk, my - .1, .22, .3, Math.PI - .3); X.stroke(); }
  else { X.beginPath(); X.moveTo(lk - .16, my); X.lineTo(lk + .16, my); X.stroke(); } }
/* ---------- distribution FIXE des persos (identité stable) ---------- */
const CAST = {
  yanis: {skin: SK.brun, hair: 'casquette', hc: '#111', cap: '#111827', top: '#374151', topType: 'sweat', pants: '#6b7280', seed: 1},
  karim: {skin: SK.mat, hair: 'fade', hc: '#1a1a1a', top: '#f97316', num: '10', shorts: '#111827', seed: 2},
  presentateur: {skin: SK.fonce, hair: 'rase', hc: '#111', top: '#1e3a8a', topType: 'sweat', pants: '#1f2937', seed: 3},
  ilyes: {skin: SK.clair, hair: 'boucles', hc: '#3b2416', top: '#ef4444', num: '7', seed: 4},
  rayan: {skin: SK.ebene, hair: 'locs', hc: '#111', top: '#22c55e', num: '9', seed: 5},
  lina: {skin: SK.mat, hair: 'queue', hc: '#2b1a10', top: '#a855f7', num: '4', seed: 6},
  sofiane: {skin: SK.brun, hair: 'afro', hc: '#140d08', top: '#0ea5e9', num: '11', seed: 7},
};
function who(n, o){ return Object.assign({}, CAST[n], o || {}); }

/* ---------- perso posé dans le décor 3D : pieds au sol, ombre, taille selon la distance ---------- */
function toon3d(x, z, Q, t){ const p = P(x, 0, z); if (!p) return; const s = 1.75*(Q.h || 1)*p[2]/10.05;
  X.fillStyle = 'rgba(0,0,0,.32)'; X.beginPath(); X.ellipse(p[0], p[1], 1.9*s, .45*s, 0, 0, 7); X.fill();
  toon(p[0], p[1] - 8.75*s, s, Q, t); }

/* marche d'un point à un autre (entrée par un côté, pas d'apparition) */
function walkTo(a, b, t0, dur, t){ const k = cl((t - t0)/dur, 0, 1), e = k < 1 ? k : 1; return {x: lerp(a[0], b[0], e), z: lerp(a[1], b[1], e), walking: k > 0 && k < 1, look: k < 1 ? Math.sign(b[0] - a[0]) : 0}; }
function toonW(x, z, Q, t){ toon3d(x, z, Q, t); }
