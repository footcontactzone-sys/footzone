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
    for (const sd of [-1, 1]){ const sw = wk*sd*.25 + (sd > 0 ? -(P.kick || 0)*1.3 : (P.kick || 0)*.15) + (sd < 0 ? (P.kickL || 0)*1.3 : 0) + sd*(P.spread || 0); X.save(); X.translate(sd*.52, 5.6); X.rotate(sw);
      if (P.pants){ X.fillStyle = P.pants; X.beginPath(); X.moveTo(-.42, -.2); X.lineTo(.42, -.2); X.lineTo(.3, 2.5); X.lineTo(-.3, 2.5); X.closePath(); X.fill(); X.fillStyle = dk(P.pants, .82); X.beginPath(); X.moveTo(.08, -.2); X.lineTo(.42, -.2); X.lineTo(.3, 2.5); X.lineTo(.1, 2.5); X.fill(); rr(-.33, 2.38, .66, .3, .1, dk(P.pants, .7)); X.strokeStyle = 'rgba(255,255,255,.5)'; X.lineWidth = .06; X.beginPath(); X.moveTo(-.4, .1); X.lineTo(-.29, 2.35); X.stroke(); } else { limb(1.6, .3, .31, .23, skin, .35); X.fillStyle = skD + '55'; X.beginPath(); X.ellipse(0, .55, .16, .1, 0, 0, 7); X.fill();
      X.save(); X.translate(0, 1.45); limb(1.3, .27, .29, .2, P.socks || '#f8fafc', .3); X.restore(); rr(-.27, 1.45, .54, .16, .05, dk(P.socks || '#f8fafc', .85)); }
      if (P.claquettes){ rr(-.29, 2.35, .58, .6, .1, '#f8fafc'); X.save(); X.translate(.1*sd, 2.86); X.scale(.52*(P.look ? Math.sign(P.look) : sd), .52);
        rr(-1.0, -.82, 2.05, .8, .38, '#f8fafc'); X.fillStyle = '#cbd5e1'; X.fillRect(-.9, -.2, 1.9, .06); rr(-1.12, -.06, 2.32, .24, .1, '#111827'); rr(-.15, -.78, 1.05, .56, .16, '#111827'); X.restore(); }
      else bootSide(.1*sd, 2.86, .52, P.look ? Math.sign(P.look) : sd, P.boots || BOOTS[(P.seed || 0) % BOOTS.length], !P.pants); X.restore(); }
    // short
    X.fillStyle = P.pants || P.shorts || '#111827'; X.beginPath(); X.moveTo(-1.02, 4.3); X.lineTo(1.02, 4.3); X.lineTo(1.18, 5.9); X.lineTo(.1, 5.9); X.lineTo(0, 5.25); X.lineTo(-.1, 5.9); X.lineTo(-1.18, 5.9); X.closePath(); X.fill();
    X.fillStyle = 'rgba(255,255,255,.08)'; X.fillRect(-1.02, 4.3, 2.04, .2); }
  // ---- bras arrière (gauche écran = bras droit du perso)
  const arm = (sd, pose) => { X.save(); X.translate(sd*1.28, 1.55);
    let a = -.1*sd; if (typeof pose === 'number') a = sd*pose; else if (pose === 'up') a = sd*-2.6 + .25*Math.sin(t*9); else if (pose === 'shrug') a = -sd*.55; else if (pose === 'hip') a = -sd*.65; else if (pose === 'point') a = sd*-1.35; else if (pose === 'phone') a = sd*.35; else a += P.walk ? -wk*sd*.3 : .03*Math.sin(t*2 + sd);
    X.rotate(a);
    const longS = P.topType === 'sweat' || P.topType === 'veste' || P.topType === 'doudoune', sl = shade(top, sd > 0 ? .9 : 1.04);
    // bras (épaule -> coude) : biceps galbé qui s'affine vers le coude
    limb(1.3, .3, .32, .21, longS ? sl : skin, .42);
    if (!longS){ X.fillStyle = skD + '44'; X.beginPath(); X.moveTo(.05, .55); X.quadraticCurveTo(.3, .8, .18, 1.25); X.lineTo(.08, 1.25); X.quadraticCurveTo(.16, .85, .05, .55); X.fill();
      // manche courte qui recouvre le haut du bras
      X.fillStyle = sl; X.beginPath(); X.moveTo(-.46, -.25); X.quadraticCurveTo(0, -.55, .46, -.25); X.lineTo(.42, .62); X.quadraticCurveTo(0, .72, -.42, .62); X.closePath(); X.fill(); rr(-.42, .52, .84, .12, .05, shade(top, .78)); }
    else { X.fillStyle = sl; X.beginPath(); X.ellipse(0, .05, .46, .42, 0, 0, 7); X.fill(); X.strokeStyle = shade(top, .72); X.lineWidth = .035; X.beginPath(); X.moveTo(-.12, .7); X.quadraticCurveTo(.05, .78, .18, .68); X.stroke(); }
    let fa = 0; if (pose === 'shrug') fa = -sd*1.7; if (pose === 'hip') fa = sd*1.35; if (pose === 'phone') fa = -sd*2.3; X.translate(0, 1.22); X.rotate(fa);
    // coude + avant-bras (galbe près du coude, poignet fin)
    el(0, 0, .21, .21, longS ? sl : skin);
    limb(1.45, .22, .25, .15, longS ? sl : skin, .3);
    if (longS){ rr(-.24, 1.18, .48, .22, .08, shade(top, .75)); X.strokeStyle = shade(top, .72); X.lineWidth = .03; X.beginPath(); X.moveTo(-.1, .55); X.quadraticCurveTo(.05, .62, .16, .52); X.stroke(); }
    else { X.fillStyle = skD + '40'; X.beginPath(); X.moveTo(.04, .1); X.quadraticCurveTo(.26, .35, .14, 1.4); X.lineTo(.06, 1.4); X.quadraticCurveTo(.14, .4, .04, .1); X.fill(); X.fillStyle = skin; X.beginPath(); X.ellipse(0, 1.4, .17, .1, 0, 0, 7); X.fill(); }
    toonHand(sd, pose, skin, skD); if (pose === 'point'){ rr(-.08, 1.75, .16, .6, .08, skin); } if (pose === 'phone'){ X.save(); X.translate(0, 1.75); X.rotate(-fa - a + .1*sd); el(0, .62, .42, .26, skin); phoneSmall(t); rr(-.56, -.05, .16, .5, .08, skin); for (let q = 0; q < 3; q++) el(.47, -.25 + q*.22, .09, .08, skin); X.restore(); } X.restore(); };
  const AL = (P.arms && P.arms.l) || 'down', AR = (P.arms && P.arms.r) || 'down';
  // ---- torse
  { const gt = X.createLinearGradient(-1.4, 0, 1.4, 0); gt.addColorStop(0, shade(top, 1.06)); gt.addColorStop(1, shade(top, .86)); X.fillStyle = gt; } X.beginPath(); X.moveTo(-1.3, 1.2); X.quadraticCurveTo(-1.55, 1.35, -1.42, 2.1); X.bezierCurveTo(-1.15, 3.2, -.98, 3.9, -1.0, 4.45); X.lineTo(1.0, 4.45); X.bezierCurveTo(.98, 3.9, 1.15, 3.2, 1.42, 2.1); X.quadraticCurveTo(1.55, 1.35, 1.3, 1.2); X.quadraticCurveTo(0, .95, -1.3, 1.2); X.fill();
  X.fillStyle = topD; X.beginPath(); X.moveTo(.55, 1.15); X.quadraticCurveTo(1.55, 1.3, 1.42, 2.1); X.bezierCurveTo(1.15, 3.2, .98, 3.9, 1.0, 4.45); X.lineTo(.6, 4.45); X.quadraticCurveTo(.85, 2.8, .55, 1.15); X.fill();
  if (P.topType === 'doudoune'){ // doudoune matelassée : bourrelets, coutures, zip, gros col
    for (const yy of [1.75, 2.45, 3.15, 3.85]){ X.strokeStyle = topD; X.lineWidth = .09; X.beginPath(); X.moveTo(-1.38, yy); X.quadraticCurveTo(0, yy + .22, 1.38, yy); X.stroke();
      X.strokeStyle = shade(top, 1.3); X.lineWidth = .05; X.beginPath(); X.moveTo(-1.2, yy - .28); X.quadraticCurveTo(0, yy - .1, 1.2, yy - .28); X.stroke();
      for (const sd of [-1, 1]) el(sd*1.42, yy - .32, .16, .3, sd > 0 ? topD : shade(top, 1.04)); }
    rr(-1.12, 4.15, 2.24, .36, .14, topD); X.strokeStyle = '#d1d5db'; X.lineWidth = .06; X.beginPath(); X.moveTo(0, 1.25); X.lineTo(0, 4.45); X.stroke(); rr(-.07, 1.5, .14, .26, .04, '#e5e7eb');
    X.fillStyle = shade(top, .9); X.beginPath(); X.ellipse(0, 1.08, 1.0, .46, 0, 0, 7); X.fill(); X.fillStyle = topD; X.beginPath(); X.ellipse(0, 1.0, .62, .26, 0, 0, 7); X.fill(); }
  else if (P.topType === 'veste'){ rr(-1.08, 4.2, 2.16, .3, .1, topD);
    X.strokeStyle = '#d1d5db'; X.lineWidth = .07; X.beginPath(); X.moveTo(0, 1.2); X.lineTo(0, 4.45); X.stroke(); rr(-.07, 1.45, .14, .28, .04, '#e5e7eb');
    X.fillStyle = topD; X.beginPath(); X.moveTo(-.62, .95); X.quadraticCurveTo(0, .78, .62, .95); X.lineTo(.5, 1.45); X.quadraticCurveTo(0, 1.25, -.5, 1.45); X.closePath(); X.fill();
    X.strokeStyle = shade(top, 1.35); X.lineWidth = .05; X.beginPath(); X.moveTo(-1.38, 2.0); X.lineTo(-1.3, 4.2); X.moveTo(1.38, 2.0); X.lineTo(1.3, 4.2); X.stroke();
    if (typeof IMGS !== 'undefined' && IMGS.pin && IMGS.word){ const lx = .78, ly = 1.95; X.drawImage(IMGS.pin, lx - .2, ly - .44, .4, .42); X.drawImage(IMGS.word, lx - .38, ly + .03, .76, .76*127/795); } }
  else if (P.topType === 'sweat'){ if (P.logo && typeof IMGS !== 'undefined' && IMGS.pin) X.drawImage(IMGS.pin, .3, 2.05, .42, .44); X.strokeStyle = topD; X.lineWidth = .12; X.beginPath(); X.moveTo(-.58, 3.15); X.lineTo(.58, 3.15); X.lineTo(.7, 4.0); X.lineTo(-.7, 4.0); X.closePath(); X.stroke(); X.beginPath(); X.moveTo(-.25, 1.15); X.lineTo(-.3, 2.2); X.moveTo(.25, 1.15); X.lineTo(.3, 2.2); X.stroke(); rr(-1.08, 4.2, 2.16, .3, .1, topD); }
  else if (P.topType !== 'veste'){ X.fillStyle = topL; X.beginPath(); X.moveTo(-.45, 1.1); X.lineTo(0, 1.7); X.lineTo(.45, 1.1); X.closePath(); X.fill(); X.fillStyle = skin; X.beginPath(); X.moveTo(-.32, 1.08); X.lineTo(0, 1.55); X.lineTo(.32, 1.08); X.closePath(); X.fill();
    if (P.num){ X.fillStyle = 'rgba(255,255,255,.92)'; X.font = '400 1.15px Anton'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText(P.num, -.1, 2.9); } }
  arm(-1, AL); arm(1, AR);
  if (P.topType === 'sweat'){ X.fillStyle = topD; X.beginPath(); X.ellipse(0, 1.0, .95, .42, 0, 0, 7); X.fill(); X.fillStyle = shade(top, .6); X.beginPath(); X.ellipse(0, 1.02, .6, .26, 0, 0, 7); X.fill(); X.fillStyle = top; X.beginPath(); X.ellipse(0, 1.22, .98, .2, 0, 0, Math.PI); X.fill(); }
  // ---- cou long dégradé + col en V (copie des visages de référence)
  { const g = X.createLinearGradient(0, 0, 0, 1.6); g.addColorStop(0, shade(skin, .62)); g.addColorStop(1, shade(skin, .95)); X.fillStyle = g;
    X.beginPath(); X.moveTo(-.27, .3); X.lineTo(.27, .3); X.lineTo(.27, 1.3); X.quadraticCurveTo(0, 1.6, -.27, 1.3); X.closePath(); X.fill();
    X.fillStyle = topD; X.beginPath(); X.moveTo(-.12, 1.5); X.lineTo(0, 1.68); X.lineTo(.12, 1.5); X.closePath(); X.fill(); }
  const lk = (P.look || 0)*.1;
  X.save(); X.translate(lk*.6, -.36); X.scale(.98, 1.18);
  headRef(P, t, lk);
  X.restore();
  X.restore(); }
/* crampons / baskets vus de profil (pointe vers dir) */
const BOOTS = ['#111827', '#1d4ed8', '#f8fafc', '#dc2626', '#16a34a', '#f59e0b', '#7c3aed'];
function bootSide(x, y, s, dir, col, studs = true, acc){ X.save(); X.translate(x, y); X.scale(s*dir, s);
  const light = col === '#f8fafc', dkc = shade(col, light ? .8 : .7); acc = acc || (light ? '#111827' : col === '#f59e0b' ? '#111827' : '#f8fafc');
  if (!studs){ rr(-1.05, -.16, 2.2, .26, .12, '#f1f5f9'); X.fillStyle = '#cbd5e1'; X.fillRect(-1.0, .02, 2.1, .05); }
  X.fillStyle = col; X.beginPath(); X.moveTo(-1, studs ? 0 : -.14); X.lineTo(-1.03, -.55); X.quadraticCurveTo(-1.0, -.9, -.68, -.9); X.lineTo(-.18, -.82); X.quadraticCurveTo(.12, -.56, .55, -.44); X.quadraticCurveTo(1.12, -.32, 1.13, -.1); X.quadraticCurveTo(1.13, studs ? 0 : -.14, 1.0, studs ? 0 : -.14); X.closePath(); X.fill();
  X.fillStyle = dkc; X.beginPath(); X.moveTo(-1.03, -.55); X.quadraticCurveTo(-1.0, -.9, -.68, -.9); X.lineTo(-.6, -.62); X.quadraticCurveTo(-.85, -.6, -1.03, -.3); X.closePath(); X.fill();
  X.strokeStyle = acc; X.lineWidth = .1; X.lineCap = 'round'; X.beginPath(); X.moveTo(-.65, -.22); X.quadraticCurveTo(.0, -.08, .62, -.34); X.stroke();
  X.strokeStyle = light ? '#94a3b8' : '#e5e7eb'; X.lineWidth = .04; for (let i = 0; i < 4; i++){ const lx = -.12 + i*.16, ly = -.74 + i*.08; X.beginPath(); X.moveTo(lx - .06, ly - .02); X.lineTo(lx + .08, ly + .05); X.stroke(); }
  if (studs){ rr(-1.04, -.07, 2.17, .12, .06, light ? '#cbd5e1' : '#0b0f19'); X.fillStyle = light ? '#94a3b8' : '#e5e7eb';
    for (const sx of [-.85, -.55, .15, .45, .78]){ X.beginPath(); X.moveTo(sx - .08, .05); X.lineTo(sx + .08, .05); X.lineTo(sx + .05, .22); X.lineTo(sx - .05, .22); X.closePath(); X.fill(); } }
  X.restore(); }
/* écran de téléphone réaliste (repère : centre du tél) */
function phoneSmall(t){ X.save(); rr(-.44, -.9, .88, 1.8, .17, '#0a0a0c'); rr(-.43, -.89, .86, 1.78, .16, '#26262b'); rr(-.39, -.84, .78, 1.68, .13, '#000');
  const g = X.createLinearGradient(0, -.8, 0, .8); g.addColorStop(0, '#1e3a8a'); g.addColorStop(.55, '#6d28d9'); g.addColorStop(1, '#0f766e'); X.fillStyle = g; X.beginPath(); X.roundRect(-.36, -.81, .72, 1.62, .11); X.fill();
  rr(-.12, -.76, .24, .07, .035, '#000');
  X.fillStyle = 'rgba(255,255,255,.95)'; X.font = '700 .26px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillText('21:04', 0, -.5);
  const pop = cl(((t*.6) % 3) - .4, 0, 1); X.globalAlpha = pop; rr(-.32, -.22, .64, .24, .06, 'rgba(255,255,255,.9)'); el(-.23, -.1, .05, .05, '#22c55e'); rr(-.14, -.15, .38, .04, .02, '#334155'); rr(-.14, -.07, .28, .035, .02, '#94a3b8'); X.globalAlpha = 1;
  rr(-.13, .72, .26, .03, .015, 'rgba(255,255,255,.8)'); X.restore(); }
/* segment de membre effilé : largeur w0 en haut, galbe wm à « at », w1 en bas */
function limb(L, w0, wm, w1, c, at){ X.fillStyle = c; X.beginPath(); X.moveTo(-w0, 0); X.bezierCurveTo(-wm*1.08, L*at*.6, -wm, L*at*1.4, -w1, L); X.quadraticCurveTo(0, L + w1*.6, w1, L); X.bezierCurveTo(wm, L*at*1.4, wm*1.08, L*at*.6, w0, 0); X.quadraticCurveTo(0, -w0*.6, -w0, 0); X.fill(); }
/* main dessinée : paume, 4 doigts, pouce côté corps */
function toonHand(sd, pose, skin, skD){ if (pose === 'phone') return;
  const fist = pose === 'point' || pose === 'hip'; X.save(); X.translate(0, 1.42); X.scale(1.3, 1.3); X.translate(0, -1.42);
  rr(-.27, 1.42, .54, .46, .16, skin);
  if (!fist){ for (let i = 0; i < 4; i++){ const fx = -.2 + i*.133, L = [.3, .36, .34, .27][i]; rr(fx - .06, 1.76, .12, L, .06, skin); X.strokeStyle = skD; X.lineWidth = .025; X.beginPath(); X.moveTo(fx + .066, 1.8); X.lineTo(fx + .066, 1.76 + L - .05); X.stroke(); } }
  else { rr(-.26, 1.74, .52, .2, .09, skin); X.strokeStyle = skD; X.lineWidth = .025; for (let i = 1; i < 4; i++){ X.beginPath(); X.moveTo(-.26 + i*.13, 1.78); X.lineTo(-.26 + i*.13, 1.92); X.stroke(); } }
  X.save(); X.translate(-sd*.22, 1.56); X.rotate(sd*(fist ? .3 : .6)); rr(-.06, 0, .12, .28, .06, skin); X.strokeStyle = skD; X.lineWidth = .02; X.beginPath(); X.moveTo(-.03, .2); X.lineTo(.03, .2); X.stroke(); X.restore();
  X.fillStyle = skD + '55'; X.fillRect(-.22, 1.72, .44, .03); X.restore(); }
/* tête façon références : crâne rond, joues qui descendent vers un menton arrondi, dégradé, ombre sous les cheveux */
function headPath(){ X.beginPath(); X.moveTo(-.95, -.05); X.arc(0, -.05, .95, Math.PI, 0); X.bezierCurveTo(.95, .6, .55, 1.08, 0, 1.1); X.bezierCurveTo(-.55, 1.08, -.95, .6, -.95, -.05); X.closePath(); }
function headRef(P, t, lk){ const skin = P.skin, h = P.hair, hc = P.hc;
  if (h === 'locs2'){ for (const sd of [-1, 1]) for (let i = 0; i < 3; i++){ const x = sd*(.78 + i*.2), y0 = -.2 + i*.08, L = 2.3 - i*.12; rr(x - .13, y0, .26, L, .13, shade(hc, 1 - i*.06)); X.strokeStyle = shade(hc, 1.45); X.lineWidth = .025; for (let k = .25; k < L; k += .2){ X.beginPath(); X.moveTo(x - .11, y0 + k); X.lineTo(x + .11, y0 + k); X.stroke(); } } }
  // oreilles
  for (const sd of [-1, 1]){ el(sd*.97, .08, .22, .3, shade(skin, .9)); el(sd*.99, .1, .1, .17, shade(skin, .72)); }
  // visage + dégradé
  const g = X.createRadialGradient(-.15, .35, .1, 0, .2, 1.25); g.addColorStop(0, shade(skin, 1.08)); g.addColorStop(1, shade(skin, .82)); X.fillStyle = g; headPath(); X.fill();
  X.save(); headPath(); X.clip(); const g2 = X.createLinearGradient(0, -.6, 0, .05); g2.addColorStop(0, 'rgba(40,20,10,.45)'); g2.addColorStop(1, 'rgba(40,20,10,0)'); X.fillStyle = g2; X.fillRect(-1, -1.1, 2, 1.2); X.restore();
  hairRef(P);
  faceRef(P, t, lk); }
function hairRef(P){ const c = P.hc, h = P.hair;
  if (h === 'tresses'){ X.fillStyle = c; X.beginPath(); X.moveTo(-.97, .02); X.arc(0, -.05, .98, Math.PI + .05, -.05); X.lineTo(.9, .08); X.lineTo(.8, -.28); X.quadraticCurveTo(0, -.42, -.8, -.28); X.lineTo(-.9, .08); X.closePath(); X.fill();
    X.strokeStyle = shade(c, 2.2); X.lineWidth = .035; for (let i = -6; i <= 6; i++){ const a = -Math.PI/2 + i*.21; X.beginPath(); X.moveTo(Math.cos(a)*.2, -.6 + Math.sin(a)*.2); X.lineTo(Math.cos(a)*.92, -.08 + Math.sin(a)*.95*.92); X.stroke(); } }
  else if (h === 'court' || h === 'fade'){ X.fillStyle = c; X.beginPath(); X.moveTo(-.96, -.28); X.arc(0, -.05, .99, Math.PI + .24, -.24); X.quadraticCurveTo(.6, -.5, 0, -.52); X.quadraticCurveTo(-.7, -.5, -.96, -.28); X.closePath(); X.fill();
    X.fillStyle = 'rgba(255,255,255,.07)'; X.beginPath(); X.ellipse(-.2, -.75, .5, .18, -.2, 0, 7); X.fill(); }
  else if (h === 'locs2'){ for (let i = 0; i < 11; i++){ const a = Math.PI + .1 + i*(Math.PI - .2)/10; el(Math.cos(a)*.92, -.12 + Math.sin(a)*.95, .19, .19, shade(c, i % 2 ? 1 : .9)); } X.fillStyle = c; X.beginPath(); X.arc(0, -.05, .9, Math.PI, 0); X.quadraticCurveTo(0, -.35, -.9, -.05); X.fill(); }
  else if (h === 'degrade' || h === 'taper'){
    // côtés en dégradé (cheveux -> peau)
    const fadeTop = h === 'degrade' ? -.5 : -.3;
    for (const sd of [-1, 1]){ const gx = X.createLinearGradient(0, fadeTop, 0, .25); gx.addColorStop(0, c); gx.addColorStop(1, hexA(c, 0)); X.fillStyle = gx; X.beginPath(); X.moveTo(sd*.97, fadeTop - .15); X.lineTo(sd*.97, .25); X.lineTo(sd*.78, .25); X.lineTo(sd*.74, fadeTop - .15); X.closePath(); X.fill(); }
    // dessus
    X.fillStyle = c; X.beginPath(); X.moveTo(-.9, -.42); X.arc(0, -.05, .99, Math.PI + .38, -.38); X.lineTo(.62, -.55);
    if (h === 'taper'){ X.lineTo(.5, -.45); X.lineTo(-.5, -.45); } else { X.quadraticCurveTo(0, -.66, -.62, -.55); }
    X.closePath(); X.fill();
    if (P.curl){ // boucles aérées : volume sur le dessus, mèches qui tombent un peu sur le front
      const R = rnd(77 + (P.seed || 0)*13);
      for (let row = 0; row < 3; row++){ const n = 7 - row, rad = [1.02, .82, .55][row], yc = [-.2, -.42, -.62][row];
        for (let i = 0; i < n; i++){ const a = Math.PI + .3 + i*(Math.PI - .6)/(n - 1), rr_ = .2 + R()*.09, jx = (R() - .5)*.08, jy = (R() - .5)*.08;
          const cx = Math.cos(a)*rad + jx, cy = yc + Math.sin(a)*(rad*.95) + jy; el(cx, cy, rr_, rr_*.92, shade(c, .9 + R()*.35));
          X.strokeStyle = shade(c, 1.6); X.lineWidth = .035; X.beginPath(); X.arc(cx - rr_*.15, cy - rr_*.1, rr_*.55, Math.PI*1.1, Math.PI*1.9); X.stroke(); } }
      for (const [fx, fy, fr] of [[-.35, -.42, .17], [.05, -.48, .19], [.42, -.4, .16]]){ el(fx, fy, fr, fr*1.05, shade(c, 1.15)); X.strokeStyle = shade(c, 1.7); X.lineWidth = .03; X.beginPath(); X.arc(fx, fy + .03, fr*.55, .2, Math.PI - .2); X.stroke(); } }
    else { X.fillStyle = 'rgba(255,255,255,.08)'; X.beginPath(); X.ellipse(-.2, -.75, .45, .14, -.2, 0, 7); X.fill(); }
    // contour net (lineup) sur les tempes
    for (const sd of [-1, 1]){ X.fillStyle = c; X.beginPath(); X.moveTo(sd*.62, -.55); X.lineTo(sd*.86, -.5); X.lineTo(sd*.86, -.18); X.lineTo(sd*.74, -.18); X.closePath(); X.fill(); } }
  else hair2(P); }
function hexA(h, a){ h = h.replace('#', ''); if (h.length === 3) h = h.split('').map(x => x + x).join(''); const n = parseInt(h, 16); return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})`; }
/* barbe, bouc, moustache */
function beardRef(P){ const b = P.beard; if (!b) return; const c = P.bc || P.hc || '#111';
  X.save(); headPath(); X.clip(); X.fillStyle = c;
  if (b === 'barbe'){ X.globalAlpha = .92; X.beginPath(); X.moveTo(-1, .05); X.lineTo(-.82, .05); X.quadraticCurveTo(-.7, .62, -.3, .66); X.lineTo(.3, .66); X.quadraticCurveTo(.7, .62, .82, .05); X.lineTo(1, .05); X.lineTo(1, 1.3); X.lineTo(-1, 1.3); X.closePath(); X.fill(); X.globalAlpha = 1; }
  if (b === 'bouc' || b === 'barbe'){ X.beginPath(); X.ellipse(0, .98, .26, .2, 0, 0, 7); X.fill(); X.fillRect(-.06, .84, .12, .1); }
  if (b === 'bouc' || b === 'barbe' || b === 'moustache'){ X.beginPath(); X.moveTo(-.3, .74); X.quadraticCurveTo(0, .6, .3, .74); X.quadraticCurveTo(0, .69, -.3, .74); X.lineTo(-.3, .74); X.fill(); rr(-.27, .65, .54, .09, .045, c); }
  X.restore(); }
function faceRef(P, t, lk){ const m = P.mood || 'neutre', talk = (P.talk === 'voice' ? (typeof speaking === 'function' && speaking(t)) : P.talk) ? Math.abs(Math.sin(t*13 + (P.seed || 0)))*.22 : 0, blink = ((t + (P.seed || 0)*.37) % 3.7) < .1;
  const sk = P.skin, dark = shade(sk, .5) === sk ? '#111' : '#14100d';
  // sourcils épais arrondis
  X.lineCap = 'round'; X.strokeStyle = '#120c09'; X.lineWidth = .15;
  const ang = {colere: .2, triste: -.14, surpris: -.06, neutre: 0, content: -.03, rire: -.05}[m] ?? 0, up = m === 'surpris' ? -.08 : 0;
  for (const sd of [-1, 1]){ X.beginPath(); X.moveTo(sd*.64 + lk, -.08 + up - ang*.7); X.lineTo(sd*.2 + lk, -.06 + up + ang*.7); X.stroke(); }
  // yeux : disques sombres + reflet
  for (const sd of [-1, 1]){ const ex = sd*.36 + lk*1.3, ey = .12;
    if (blink || m === 'rire'){ X.lineWidth = .08; X.beginPath(); X.arc(ex, ey + .04, .13, Math.PI*1.1, -Math.PI*.1); X.stroke(); continue; }
    el(ex, ey + .07, .13, m === 'surpris' ? .16 : .14, '#120c09'); el(ex + .045, ey + .03, .037, .037, '#e5e7eb'); }
  // nez en L
  X.strokeStyle = shade(sk, .6); X.lineWidth = .11; X.lineJoin = 'round'; X.beginPath(); X.moveTo(lk*1.4 - .01, .3); X.lineTo(lk*1.4 - .08, .56); X.lineTo(lk*1.4 + .08, .58); X.stroke();
  beardRef(P);
  // bouche
  const my = .8;
  if (talk > .03 && m !== 'rire'){ el(lk, my, .19, .05 + talk*.45, '#4a1512'); el(lk, my + .05 + talk*.22, .11, .04 + talk*.12, '#e0703f'); }
  else if (m === 'colere' || m === 'triste'){ X.strokeStyle = '#4a2512'; X.lineWidth = .13; X.beginPath(); X.arc(lk, my + .2, .26, Math.PI + .6, -.6); X.stroke(); }
  else if (m === 'rire'){ X.fillStyle = '#4a1512'; X.beginPath(); X.moveTo(lk - .3, my - .06); X.quadraticCurveTo(lk, my + .4, lk + .3, my - .06); X.closePath(); X.fill(); rr(lk - .2, my - .05, .4, .09, .02, '#fff'); }
  else if (m === 'surpris'){ el(lk, my, .13, .17, '#4a1512'); el(lk, my + .07, .08, .06, '#e0703f'); }
  else if (m === 'dents'){ rr(lk - .27, my - .09, .54, .2, .09, '#5a1d16'); rr(lk - .19, my - .06, .38, .1, .02, '#fff'); }
  else if (m === 'content'){ X.strokeStyle = '#4a2512'; X.lineWidth = .09; X.beginPath(); X.arc(lk, my - .12, .2, .35, Math.PI - .35); X.stroke(); }
  else { X.strokeStyle = P.beard ? '#7a3a2a' : '#4a2512'; X.lineWidth = .09; X.beginPath(); X.moveTo(lk - .14, my); X.lineTo(lk + .14, my); X.stroke(); } }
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
  if (h === 'bonnet'){ const bc = P.cap || '#b91c1c'; X.fillStyle = bc; X.beginPath(); X.moveTo(-1.02, -.3); X.quadraticCurveTo(-1.06, -1.42, 0, -1.42); X.quadraticCurveTo(1.06, -1.42, 1.02, -.3); X.closePath(); X.fill();
    X.strokeStyle = shade(bc, .75); X.lineWidth = .05; for (let i = -4; i <= 4; i++){ X.beginPath(); X.moveTo(i*.2, -.5); X.quadraticCurveTo(i*.24, -1.0, i*.12, -1.36); X.stroke(); }
    rr(-1.08, -.56, 2.16, .34, .14, shade(bc, .82)); X.strokeStyle = shade(bc, 1.25); X.lineWidth = .04; X.beginPath(); X.moveTo(-1.0, -.4); X.lineTo(1.0, -.4); X.stroke();
    el(0, -1.5, .26, .24, '#f8fafc'); el(-.07, -1.56, .1, .08, '#ffffff'); }
  if (h === 'queue'){ X.fillStyle = c; X.beginPath(); X.moveTo(-.98, .2); X.quadraticCurveTo(-1.05, -1.25, 0, -1.22); X.quadraticCurveTo(1.05, -1.25, .98, .2); X.quadraticCurveTo(.6, -.6, 0, -.65); X.quadraticCurveTo(-.6, -.6, -.98, .2); X.fill(); }
  if (h === 'rase'){ el(0, -.55, .93, .62, c + '55', Math.PI, 0); } }
/* ---------- distribution FIXE des persos (identité stable) ---------- */
const CAST = {
  yanis: {skin: SK.brun, hair: 'casquette', hc: '#111', beard: 'bouc', cap: '#111827', top: '#374151', topType: 'sweat', pants: '#6b7280', seed: 1},
  karim: {skin: SK.clair, hair: 'degrade', boots: '#f97316', hc: '#141414', top: '#f0812f', num: '', shorts: '#111827', seed: 2},
  presentateur: {skin: '#c08a5e', hair: 'taper', curl: true, hc: '#2b1a10', beard: 'bouc', top: '#166534', topType: 'sweat', logo: true, pants: '#1f2937', seed: 3},
  ilyes: {skin: SK.clair, hair: 'taper', curl: true, hc: '#3b2416', beard: 'moustache', top: '#ef4444', num: '7', seed: 4},
  rayan: {skin: '#4a2a17', hair: 'tresses', hc: '#0d0d0d', top: '#3f9a59', num: '', seed: 5},
  lina: {skin: SK.mat, hair: 'queue', hc: '#2b1a10', top: '#a855f7', num: '4', seed: 6},
  sofiane: {skin: '#7a4a2c', hair: 'locs2', hc: '#3a2414', top: '#2a3f66', num: '', seed: 7},
};
function who(n, o){ return Object.assign({}, CAST[n], o || {}); }

/* ---------- perso posé dans le décor 3D : pieds au sol, ombre, taille selon la distance ---------- */
function toon3d(x, z, Q, t){ const p = P(x, 0, z); if (!p) return; const s = 1.75*1.12*(Q.h || 1)*p[2]/10.05;
  X.fillStyle = 'rgba(0,0,0,.32)'; X.beginPath(); X.ellipse(p[0], p[1], 1.9*s, .45*s, 0, 0, 7); X.fill();
  toon(p[0], p[1] - 8.75*s, s, Q, t); }

/* marche d'un point à un autre (entrée par un côté, pas d'apparition) */
function walkTo(a, b, t0, dur, t){ const k = cl((t - t0)/dur, 0, 1), e = k < 1 ? k : 1; return {x: lerp(a[0], b[0], e), z: lerp(a[1], b[1], e), walking: k > 0 && k < 1, look: k < 1 ? Math.sign(b[0] - a[0]) : 0}; }
function toonW(x, z, Q, t){ toon3d(x, z, Q, t); }
